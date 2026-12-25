"""Run after build.py. No external packages or network required."""
import json
import sqlite3
import unittest
import zipfile

from build import ROOT, ADDRESS

DIST = ROOT / 'dist'


class PackageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with zipfile.ZipFile(DIST / 'jp_address.edp') as archive:
            assert archive.namelist() == ['plugin.yaml', 'NOTICE.txt']
            cls.plugin = json.loads(archive.read('plugin.yaml'))
            cls.notice = archive.read('NOTICE.txt')
        cls.presets = cls.plugin['presets']
        cls.fields = cls.plugin['fields']

    def test_distribution(self):
        self.assertEqual(self.plugin['id'], 'jp_address')
        self.assertEqual(self.plugin['api'], '1.1')
        self.assertEqual(len(self.presets), 795)
        with zipfile.ZipFile(ROOT / 'jp_address.edp') as published:
            self.assertEqual(self.plugin, json.loads(published.read('plugin.yaml')))
            self.assertEqual(self.notice, published.read('NOTICE.txt'))

    def test_fields(self):
        db = sqlite3.connect(DIST / 'presets.db')
        native = dict(db.execute('select name,key from fields'))
        db.close()
        expected = ['addr:' + k for k in (
            'postcode province county city suburb quarter neighbourhood '
            'block_number housenumber housename floor unit').split()]
        for pid, preset in self.presets.items():
            with self.subTest(preset=pid):
                self.assertIs(preset['standard'], False)
                main = preset['fields']
                inputs = [self.fields[x] for x in main[1:13]]
                self.assertEqual([f['key'] for f in inputs], expected)
                self.assertEqual([f['label'] for f in inputs], [v for _, v in ADDRESS])
                self.assertTrue(all(f['type'] == 'text' for f in inputs))
                ids = main + preset['moreFields']
                self.assertTrue({'address', 'level', 'addr_door'}.isdisjoint(ids))
                keys = [self.fields[x]['key'] if x in self.fields else native[x] for x in ids]
                self.assertEqual(len(keys), len(set(keys)))
                self.assertTrue(preset['tags'])
                self.assertNotIn('*', preset['tags'].values())
                self.assertTrue(preset['addTags'])
                self.assertFalse(any(k.startswith('addr:') for k in preset['addTags']))

    def test_matching(self):
        def best(tags):
            matches = (k for k, p in self.presets.items() if p['tags'].items() <= tags.items())
            return max(matches, key=lambda k: len(self.presets[k]['tags']), default=None)

        for pid in ['amenity/cafe', 'amenity/post_office', 'office/it',
                    'shop/convenience', 'building/house', 'amenity/post_box']:
            self.assertEqual(best(self.presets[pid]['addTags']), pid)
        self.assertEqual(best(dict(amenity='cafe', building='yes')), 'amenity/cafe')
        self.assertEqual(best(dict(building='yes')), 'building')
        self.assertIsNone(best({'addr:housenumber': '1'}))
        self.assertIsNone(best({'shop': 'unlisted'}))
        self.assertIn('jpcafe', self.presets['amenity/cafe']['name'])


if __name__ == '__main__':
    unittest.main()

