import json
import re
import unittest
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / 'index.html').read_text(encoding='utf-8')
MATCH = re.search(r'const DATA = (\[.*?\]);\s*\nconst I18N', HTML, re.S)

class DirectoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not MATCH:
            raise AssertionError('DATA block not found')
        cls.data = json.loads(MATCH.group(1))

    def test_focus_ring_covers_select_and_summary(self):
        self.assertRegex(HTML, r':where\([^)]*select[^)]*summary[^)]*\):focus-visible')

    def test_sources_and_docs_are_https_and_ids_are_slugs(self):
        for item in self.data:
            self.assertRegex(item['id'], r'^[a-z0-9][a-z0-9._-]*$', item['id'])
            for key in ('docs',):
                if item.get(key):
                    self.assertTrue(item[key].startswith('https://'), (item['id'], key))
            for src in item.get('sources', []):
                self.assertTrue(src.startswith('https://'), (item['id'], src))
            self.assertEqual(len(item.get('sources', [])) == len(set(item.get('sources', []))), True, item['id'])
            self.assertTrue(item['name'] == item['name'].strip(), item['id'])

    def test_clear_all_reaches_the_url_and_keeps_one_history_entry(self):
        # Clearing must push one entry even when the next URL is the bare path.
        self.assertRegex(HTML, r'if\(s===lastUrlState&&mode!=="push"\)return;')
        self.assertRegex(HTML, r'navMode=had\?"push":"replace";')
        self.assertIn('id="reset"', HTML)

    def test_clear_all_captures_active_filters_before_resetting_them(self):
        reset = re.search(r'function resetAll\(\)\{(.*?)\n\}', HTML, re.S)
        self.assertIsNotNone(reset)
        body = reset.group(1)
        self.assertLess(body.index('const had='), body.index('q="";'))
        self.assertRegex(body, r'const had=q\.trim\(\)\|\|cat!=="\*"\|\|apiOnly\|\|freeOnly\|\|oaiOnly\|\|tagFilter\|\|irFilter\|\|savedOnly\|\|sortBy!=="default";')
        self.assertIn('freeOnly=false; oaiOnly=false; savedOnly=false;', body)
        self.assertIn('navMode=had?"push":"replace";', body)

    def test_start_shortlist_ids_exist(self):
        shortlist = re.search(r'const START=\[(.*?)\];', HTML)
        self.assertIsNotNone(shortlist)
        ids = set(re.findall(r'"([^"]+)"', shortlist.group(1)))
        self.assertGreaterEqual(len(ids), 3)
        self.assertTrue(ids <= {item['id'] for item in self.data})

    def test_compare_picks_are_capped_and_escaped(self):
        self.assertRegex(HTML, r'const CMP_MAX=\d+;')
        self.assertIn('else if(cmpIds.length<CMP_MAX)cmpIds.push(id);', HTML)
        self.assertIn('data-cmpadd="${esc(d.id)}"', HTML)

    def test_hero_shows_the_filtered_count(self):
        self.assertIn('id="s-show"', HTML)
        self.assertRegex(HTML, r'heroN\.textContent=fmt\(list\.length\);')

    def test_new_badge_expires_after_three_days(self):
        self.assertIn('function isNewEntry(d)', HTML)
        # Future-dated entries must not show as new: lower bound as well as the 3-day window.
        self.assertIn('Date.now()-added>=0&&Date.now()-added<3*864e5', HTML)
        self.assertIn('b-new', HTML)
        for item in self.data:
            if item.get('addedAt'):
                self.assertRegex(item['addedAt'], r'^\d{4}-\d{2}-\d{2}$')

    def test_added_at_is_a_real_date_not_in_the_future(self):
        today = datetime.now(ZoneInfo('Asia/Tehran')).date()
        for item in self.data:
            if item.get('addedAt'):
                with self.subTest(item=item['id']):
                    added = date.fromisoformat(item['addedAt'])  # raises on impossible dates
                    self.assertLessEqual(added, today)

    def test_stats_tracker_present(self):
        self.assertIn('<script defer src="https://stats.matrixteam.cv/t.js"></script>', HTML)

    def test_sync_url_preserves_hash(self):
        self.assertIn('s?"?"+s+location.hash:location.pathname+location.hash', HTML)

    def test_tag_ids_exist_in_tags_table(self):
        block = re.search(r'const TAGS = \{(.*?)\n\};', HTML, re.S)
        self.assertIsNotNone(block)
        known = set(re.findall(r'"([a-z0-9-]+)":\[', block.group(1)))
        self.assertTrue(known)
        for item in self.data:
            for tag in item.get('tags', []):
                with self.subTest(item=item['id'], tag=tag):
                    self.assertIn(tag, known)

    def test_entries_have_unique_ids_and_descriptions(self):
        self.assertGreater(len(self.data), 0)
        ids = [item['id'] for item in self.data]
        self.assertEqual(len(ids), len(set(ids)))
        for item in self.data:
            with self.subTest(item=item.get('name')):
                self.assertTrue(item.get('name'))
                self.assertTrue(item.get('desc'))
                self.assertIn(urlparse(item['url']).scheme, ('https', 'http'))

    def test_urls_are_unique_and_https(self):
        seen = {}
        for item in self.data:
            url = item['url'].rstrip('/').lower()
            self.assertTrue(url.startswith('https://'), item['name'])
            self.assertNotIn(url, seen, f"{item['name']} duplicates {seen.get(url)}")
            seen[url] = item['name']

    def test_only_ai_api_categories(self):
        self.assertEqual({x['cat'] for x in self.data}, {'مستندات رسمی', 'پرووایدرهای معرفی‌شده'})

    def test_optional_endpoints_are_https(self):
        for item in self.data:
            if item.get('base'):
                self.assertEqual(urlparse(item['base']).scheme, 'https')

    def test_current_official_provider_set_is_present(self):
        expected = {
            'openai', 'anthropic', 'aistudio-google-com', 'deepseek-api', 'xai-api',
            'mistral-api', 'alibaba-model-studio', 'cohere-api', 'together-ai',
            'fireworks-ai', 'cerebras-inference', 'huggingface-inference',
            'replicate-api', 'perplexity-api', 'ai21-api', 'moonshot-api',
            'minimax-api', 'ibm-watsonx-api'
        }
        by_id = {item['id']: item for item in self.data}
        self.assertTrue(expected <= set(by_id))
        for item_id in expected:
            with self.subTest(item=item_id):
                item = by_id[item_id]
                self.assertEqual(item['cat'], 'مستندات رسمی')
                self.assertTrue(item['verified'])
                self.assertGreaterEqual(len(item.get('sources', [])), 2)
                self.assertIn(item['docs'], item['sources'])
                for source in item['sources']:
                    self.assertEqual(urlparse(source).scheme, 'https')

    def test_provider_specific_request_samples_are_documented(self):
        protocols = {item.get('protocol') for item in self.data}
        self.assertIn('anthropic-messages', protocols)
        self.assertIn('gemini-generate-content', protocols)
        self.assertIn('replicate-predictions', protocols)
        self.assertIn('provider-specific-no-common-endpoint', protocols)
        self.assertIn('anthropic-version: 2023-06-01', HTML)
        self.assertIn('/v1beta/models/${model}:generateContent', HTML)
        self.assertIn('/models/<owner>/<model-name>/predictions', HTML)

    def test_entries_have_complete_english_text(self):
        persian = re.compile(r'[\u0600-\u06FF]')
        for item in self.data:
            with self.subTest(item=item.get('name')):
                en = item.get('en')
                self.assertIsInstance(en, dict)
                for key in ('short', 'desc', 'offer', 'risk'):
                    value = en.get(key)
                    self.assertTrue(isinstance(value, str) and value.strip(), f'missing English {key}')
                    self.assertIsNone(persian.search(value), f'Persian text in English {key}')

    def test_i18n_blocks_exist_for_both_languages(self):
        self.assertRegex(HTML, r'\bfa:\{')
        self.assertRegex(HTML, r'\ben:\{')
        self.assertIn('const CATS_EN', HTML)

    def test_font_is_local_and_no_external_cdn(self):
        self.assertIn('@font-face', HTML)
        self.assertIn('./fonts/Vazirmatn-VF.woff2', HTML)
        font = ROOT / 'fonts' / 'Vazirmatn-VF.woff2'
        self.assertTrue(font.is_file())
        self.assertEqual(font.read_bytes()[:4], b'wOF2')
        for blocked in ('fonts.googleapis.com', 'fonts.gstatic.com', 'google.com/s2/favicons'):
            self.assertNotIn(blocked, HTML)

    def test_directory_size_and_new_official_batch(self):
        # 2026-12-29 batch: 29 official providers verified on their docs and pricing pages.
        self.assertEqual(len(self.data), 211)
        batch = {
            'hyperbolic-api', 'nebius-token-factory', 'scaleway-generative-apis', 'reka-api',
            'stepfun-api', 'byteplus-modelark', 'jina-ai-api', 'voyage-ai-api', 'stability-ai-api',
            'runway-api', 'luma-api', 'ideogram-api', 'recraft-api', 'cartesia-api',
            'speechmatics-api', 'gladia-api', 'siliconflow-api', 'amazon-bedrock',
            'microsoft-foundry', 'baseten-model-apis', 'writer-api', 'hume-ai-api', 'rev-ai-api',
            'leonardo-ai-api', 'mixedbread-api', 'featherless-api', 'inception-api', 'murf-api',
            'parasail-api'
        }
        by_id = {item['id']: item for item in self.data}
        self.assertTrue(batch <= set(by_id), batch - set(by_id))
        for item_id in batch:
            with self.subTest(item=item_id):
                item = by_id[item_id]
                self.assertEqual(item['cat'], 'مستندات رسمی')
                self.assertTrue(item['verified'])
                self.assertEqual(item.get('addedAt'), '2026-12-29')
                self.assertGreaterEqual(len(item.get('sources', [])), 2)
                self.assertIn(item['docs'], item['sources'])
                self.assertTrue(item.get('offer') and item['en'].get('offer'))

    def test_dead_entries_stay_removed(self):
        ids = {item['id'] for item in self.data}
        self.assertNotIn('wusrouter-com', ids)
        self.assertNotIn('darktrg-loc-cc', ids)
        # 01.AI announced it is stopping its open-platform API (notice dated 2026-08-03).
        self.assertNotIn('01ai-platform', ids)

    def test_no_duplicate_sites(self):
        sites = [urlparse(item['url']).hostname.removeprefix('www.') + urlparse(item['url']).path.rstrip('/') for item in self.data]
        self.assertEqual(len(sites), len(set(sites)))

    def test_layout_has_no_page_frame_and_contains_overflow(self):
        self.assertIn('Design refresh 2026-12-29', HTML)
        # Phones: hero, notices and cards run edge to edge without borders or rounded frames.
        self.assertRegex(HTML, r'@media\(max-width:640px\)\{[^@]*\.hero,\.alert,\.start,\.panel,\.empty\{margin-inline:-14px;border-radius:0\}')
        self.assertRegex(HTML, r'\.card\{border:0;')
        # Code blocks scroll inside their own box, inline code wraps, and the page itself never scrolls sideways.
        self.assertRegex(HTML, r'pre\.sample\{border:0;[^}]*overflow-x:auto')
        self.assertIn('code{overflow-wrap:anywhere}', HTML)
        self.assertIn('html,body{max-width:100%;overflow-x:clip}', HTML)


    def test_every_entry_has_a_known_category_section(self):
        groups = re.search(r'const GROUPS=\[(.*?)\n\];', HTML, re.S)
        self.assertIsNotNone(groups)
        ids = re.findall(r'\{id:"([a-z-]+)"', groups.group(1))
        self.assertEqual(ids, ['llm', 'router', 'image-video', 'speech', 'search-embed', 'doc-ocr', 'agent-tools', 'relay'])
        for item in self.data:
            with self.subTest(item=item['id']):
                self.assertIn(item.get('group'), ids)
                # community-listed relays live only in the relay section, and only there
                self.assertEqual(item['group'] == 'relay', item['cat'] == 'پرووایدرهای معرفی‌شده')

    def test_layout_has_sections_nav_filters_picks_and_stats(self):
        for needle in ('id="catnav"', 'id="catSel"', 'id="freeOnly"', 'id="oaiOnly"', 'id="statsbar"',
                       'id="s-free"', 'id="s-oai"', 'id="s-cats"', 'id="s-new"', 'class="cat-sec"',
                       'value="free"', 'value="new"', 'class="start-list picks"'):
            self.assertIn(needle, HTML)
        self.assertIn('if(freeOnly&&!isFree(d))return false;', HTML)
        self.assertIn('if(oaiOnly&&!isOai(d))return false;', HTML)
        self.assertIn('position:sticky;top:72px', HTML)

    def test_top_picks_cover_several_categories(self):
        shortlist = re.search(r'const START=\[(.*?)\];', HTML)
        ids = re.findall(r'"([^"]+)"', shortlist.group(1))
        by_id = {item['id']: item for item in self.data}
        self.assertGreaterEqual(len(ids), 6)
        self.assertGreaterEqual(len({by_id[i]['group'] for i in ids}), 5)

    def test_free_tier_tag_only_with_stated_offer(self):
        for item in self.data:
            if item.get('addedAt') == '2026-12-30' and 'free-tier' in item.get('tags', []):
                with self.subTest(item=item['id']):
                    self.assertTrue(item['en']['offer'].startswith('Per the official'))

    def test_new_official_batch_2026_12_30(self):
        batch = [item for item in self.data if item.get('addedAt') == '2026-12-30']
        self.assertGreaterEqual(len(batch), 60)
        for item in batch:
            with self.subTest(item=item['id']):
                self.assertEqual(item['cat'], 'مستندات رسمی')
                self.assertNotEqual(item['group'], 'relay')
                self.assertTrue(item['verified'])
                self.assertIn(item['protocol'], ('openai-compatible', 'provider-specific-no-common-endpoint'))
                self.assertGreaterEqual(len(item.get('sources', [])), 2)
                self.assertIn(item['docs'], item['sources'])
                for source in item['sources']:
                    self.assertEqual(urlparse(source).scheme, 'https')
        self.assertNotIn('llmsrelay-com', {item['id'] for item in self.data})

    NEW_2026_12_31 = {
        'poe-api', 'cloudflare-ai-gateway', 'coreweave-serverless-inference', 'venice-api',
        'clarifai-api', 'gmi-cloud-inference', 'meta-model-api', 'akashml-api', 'meshy-api',
        'tripo-api', 'topaz-labs-api', 'neuphonic-api', 'vapi-api', 'deepl-api', 'letta-api'
    }

    def test_new_official_batch_2026_12_31(self):
        by_id = {item['id']: item for item in self.data}
        self.assertTrue(self.NEW_2026_12_31 <= set(by_id), self.NEW_2026_12_31 - set(by_id))
        for item_id in self.NEW_2026_12_31:
            with self.subTest(item=item_id):
                item = by_id[item_id]
                self.assertEqual(item['cat'], 'مستندات رسمی')
                self.assertNotEqual(item['group'], 'relay')
                self.assertTrue(item['verified'])
                self.assertEqual(item.get('addedAt'), '2026-12-31')
                self.assertGreaterEqual(len(item.get('sources', [])), 2)
                self.assertIn(item['docs'], item['sources'])
                self.assertTrue(item['en']['offer'].startswith(('Per the official', 'No free plan')))
                if 'free-tier' in item['tags']:
                    self.assertTrue(item['en']['offer'].startswith('Per the official'))
                if item.get('base'):
                    self.assertEqual(urlparse(item['base']).scheme, 'https')

    def test_known_base_url_fixes(self):
        by_id = {item['id']: item for item in self.data}
        self.assertEqual(by_id['mistral-api']['base'], 'https://api.mistral.ai/v1')
        self.assertEqual(by_id['ai21-api']['url'], 'https://www.ai21.com/')
        self.assertIn('https://docs.ai21.com/docs/create-api-key.md', by_id['ai21-api']['sources'])

    def test_counts_in_readme_match_data(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        n = len(self.data)
        fa = str(n).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
        self.assertIn(f'lists {n} services', readme)
        self.assertIn(f'{fa} سرویس در هشت بخش', readme)

    def test_saved_filter_share_link_and_dialog_focus(self):
        self.assertIn('id="savedOnly"', HTML)
        self.assertIn('if(savedOnly&&!savedIds.has(d.id))return false;', HTML)
        self.assertIn('const SAVE_KEY="aiapi-saved";', HTML)
        self.assertIn('if(savedOnly)p.set("saved","1");', HTML)
        self.assertIn('if(detailId)p.set("p",detailId);', HTML)
        self.assertIn('data-save="${esc(d.id)}"', HTML)
        self.assertIn('if(e.key!=="Tab")return;', HTML)
        self.assertRegex(HTML, r'\.sr\{position:absolute!important;')


class PrintStyleTest(unittest.TestCase):
    def test_print_stylesheet_present(self):
        html = (Path(__file__).resolve().parent.parent / "index.html").read_text(encoding="utf-8")
        self.assertIn("@media print", html)


    def test_images_have_alt_and_blank_links_are_noopener(self):
        for tag in re.findall(r'<img\b[^>]*>', HTML):
            self.assertIn('alt=', tag, tag[:80])
        for tag in re.findall(r'<a\b[^>]*target="_blank"[^>]*>', HTML):
            self.assertIn('noopener', tag, tag[:80])


if __name__ == '__main__':
    unittest.main()
