import json
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'scripts'))
import geometry
import intake
import rank
import image_brief


def load(path): return json.loads((ROOT/path).read_text(encoding='utf-8'))

class GeometryTests(unittest.TestCase):
    def test_ratios_from_verified_frontal_2d(self):
        d=geometry.analyze(load('examples/landmarks_example.json'))
        self.assertAlmostEqual(d['ratios']['face_length_to_cheek_width'],715/530,places=4)
        self.assertAlmostEqual(sum(d['facial_thirds'].values()),1,places=3)
        self.assertIsNone(d['physical_ear_chin_cm'])
        self.assertIsNone(d['john_frieda_short_hair_heuristic'])
        self.assertLess(d['ratio_sensitivity_bounds']['face_length_to_cheek_width'][0],715/530)
    def test_hairline_hidden_does_not_generate_upper_third(self):
        data=load('examples/landmarks_example.json');data['visibility']['hairline']=False
        d=geometry.analyze(data)
        self.assertNotIn('face_length_to_cheek_width',d['ratios'])
        self.assertNotIn('facial_thirds',d)
    def test_225_rule_only_on_physical_cm(self):
        data=load('examples/landmarks_example.json'); data['physical_ear_chin_cm']=5.5
        self.assertEqual(geometry.analyze(data)['john_frieda_short_hair_heuristic'],'short-side')
        data['physical_ear_chin_cm']=6.3
        self.assertEqual(geometry.analyze(data)['john_frieda_short_hair_heuristic'],'long-side')
    def test_bad_pose_or_vertical_order_fails(self):
        data=load('examples/landmarks_example.json');data['image']['frontal']=False
        with self.assertRaises(ValueError):geometry.analyze(data)
        data=load('examples/landmarks_example.json');data['landmarks']['brow']=[600,250]
        with self.assertRaises(ValueError):geometry.analyze(data)

class IntakeTests(unittest.TestCase):
    def test_hidden_hairline_targeted_only(self):
        result=intake.assess(load('examples/manifest_example.json'))
        self.assertEqual(result['missing_photo_views'],['hairline'])
        self.assertEqual(len(result['missing_requests']),1)
        self.assertFalse(result['ready_for_full_review'])
    def test_complete_manifest(self):
        result=intake.assess(load('examples/manifest_complete.json'))
        self.assertTrue(result['ready_for_full_review'])
        self.assertEqual(result['missing_requests'],[])
    def test_missing_side_shot_is_requested(self):
        m=load('examples/manifest_complete.json');m['photos']=[p for p in m['photos'] if p['view']!='left']
        self.assertEqual(intake.assess(m)['missing_photo_views'],['left'])

class LengthTests(unittest.TestCase):
    def setUp(self):
        self.catalog=load('data/styles.json')
        self.variants=load('data/variants.json')
    def test_hard_gate_rejects_growing_forelock(self):
        f=rank.feasibility({'front':9,'top':8},{'front':{'min':2,'max':12},'top':{'min':8,'max':8}})
        self.assertEqual(f['status'],'grow_out')
        self.assertEqual(f['deficits_cm']['front'],7)
    def test_missing_required_region_never_direct(self):
        self.assertEqual(rank.feasibility({'front':4,'back':5},{'front':8})['status'],'indeterminate')
    def test_exact_boundary_allowed(self):
        self.assertEqual(rank.feasibility({'front':4},{'front':{'min':4,'max':5}})['status'],'direct')
    def test_grow_out_not_in_top3(self):
        result=rank.rank(load('examples/profile_short.json'),self.catalog,self.variants)
        self.assertEqual(result['status'],'final')
        for x in result['top3']:
            self.assertEqual(x['length_gate']['status'],'direct')
        self.assertTrue(any(x['id']=='curtains' for x in result['grow_out']))
        self.assertTrue(all(x['id']!='curtains' for x in result['top3']))
    def test_realistic_midlength_has_distinct_families(self):
        result=rank.rank(load('examples/profile_example.json'),self.catalog,self.variants)
        self.assertEqual(result['status'],'final')
        self.assertEqual(len(result['top3']),3)
        self.assertEqual(len({x['id'] for x in result['top3']}),3)
        self.assertTrue(all(x['length_gate']['status']=='direct' for x in result['top3']))
        self.assertTrue(all(x['id']!='pompadour' for x in result['top3']))
    def test_missing_back_is_indeterminate_not_eligible(self):
        result=rank.rank(load('examples/profile_unknown_back.json'),self.catalog,self.variants)
        self.assertEqual(result['status'],'needs_more_evidence')
        self.assertEqual(result['top3'],[])
        self.assertTrue(any('back' in x['length_gate']['unknown_regions'] for x in result['indeterminate']))
    def test_catalog_counts(self):
        styles=self.catalog['styles']
        self.assertEqual(sum(s['audience']=='men' for s in styles),20)
        self.assertEqual(sum(s['audience']=='women' for s in styles),10)
        for s in styles:
            self.assertTrue(set(s['min_length_cm']).issubset(rank.REGIONS))
            self.assertTrue(all(float(x)>=0 for x in s['min_length_cm'].values()))
    def test_2d_hairline_unknown_refuses_full_ranking(self):
        p=load('examples/profile_example.json');p['hair']['hairline_visibility']='unknown'
        result=rank.rank(p,self.catalog,self.variants)
        self.assertEqual(result['top3'],[])
        self.assertEqual(result['status'],'needs_more_evidence')

class ImageBriefTests(unittest.TestCase):
    def test_needs_final_status(self):
        with self.assertRaises(ValueError):image_brief.make_brief({'status':'needs_more_evidence','top3':[]})
    def test_prompt_names_and_physical_length(self):
        result=rank.rank(load('examples/profile_example.json'),load('data/styles.json'),load('data/variants.json'))
        s=image_brief.make_brief(result)
        self.assertIn('three-panel',s)
        self.assertIn('NEVER longer',s)
        self.assertIn(result['top3'][0]['name'],s)

if __name__=='__main__':unittest.main()

class GateAdditionalTests(unittest.TestCase):
    def test_unverified_photo_evidence_forces_provisional(self):
        profile=load('examples/profile_example.json');profile.pop('photo_manifest')
        outcome=rank.rank(profile,load('data/styles.json'),load('data/variants.json'))
        self.assertEqual(outcome['status'],'needs_more_evidence')
        self.assertFalse(outcome['top3'])
    def test_bad_dry_length_interval_fails(self):
        with self.assertRaises(ValueError):rank.feasibility({'front':3},{'front':{'min':8,'max':5}})
    def test_all_returned_top3_have_safe_length_windows(self):
        result=rank.rank(load('examples/profile_example.json'),load('data/styles.json'),load('data/variants.json'))
        for cut in result['top3']:
            for region,window in cut['barber_length_windows_cm'].items():
                self.assertGreaterEqual(window['maximum_safe_without_growing'],window['minimum_for_style'])

class ExtensionTests(unittest.TestCase):
    def test_women_catalog_supported(self):
        prof=load('examples/profile_example.json')
        prof['catalog']='women'
        for r in prof['hair']['dry_available_cm']:
            prof['hair']['dry_available_cm'][r]={'min':27,'max':30}
        outcome=rank.rank(prof,load('data/styles.json'),load('data/variants.json'))
        self.assertEqual(outcome['status'],'final')
        self.assertTrue(outcome['top3'])
        self.assertTrue(all(x['audience']=='women' for x in outcome['top3']))
    def test_better_image_quality_does_not_replace_vision(self):
        from photo_quality import quality
        outcome=quality(ROOT/'assets/synthetic_reference_base.png')
        self.assertGreater(outcome['width_px'],700)
        self.assertIn('NOT pose detection',outcome['caveat'])
    def test_overlay_dimensions(self):
        from overlay_landmarks import draw_overlay
        from PIL import Image
        with Image.open(ROOT/'assets/synthetic_reference_base.png') as base:
            visual=draw_overlay(base,load('examples/landmarks_example.json'))
            self.assertEqual(visual.size,base.size)
