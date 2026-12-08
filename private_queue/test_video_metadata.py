import hashlib, unittest
from video_metadata import REQUESTED_DESCRIPTION,title_only,description_with_request
from compilation_delivery import metadata

class TestRequestedMetadata(unittest.TestCase):
 def test_description_is_original_verbatim(self):
  self.assertEqual(hashlib.sha256(REQUESTED_DESCRIPTION.encode()).hexdigest(),'1605d51625152f9d743883e34326780e7da1d807387fe770ac45efdf7ddc4fc3')
 def test_title_is_exact_x_event_text_without_hashtags(self):
  self.assertEqual(title_only('حدث كذا من X'), 'حدث كذا من X')
  title=title_only('أبو سويحل 🤣🐐 '+('أ'*200))
  self.assertLessEqual(len(title.encode('utf-16-le'))//2,100)
  self.assertTrue(title.startswith('أبو سويحل 🤣🐐'))
  self.assertNotIn('#sxb',title);self.assertNotIn('#fivem',title)
  self.assertNotIn('\n',title)
 def test_short_long_caption_keeps_source_and_exact_description(self):
  desc=description_with_request('x'*6000,['المصدر: https://x.com/__eventsMT/status/123'])
  self.assertLessEqual(len(desc),4900);self.assertIn('/status/123',desc)
  self.assertIn(REQUESTED_DESCRIPTION,desc);self.assertTrue(desc.endswith('#fivem #Mtfivem'))
 def test_compilation_retains_verbatim_description_and_whole_sources(self):
  title,desc,anchor=metadata([{'post_id':str(i),'text':'اختبار الحدث'} for i in range(500)])
  self.assertIn(REQUESTED_DESCRIPTION,desc);self.assertLessEqual(len(desc),4900)
  self.assertIn('/status/0',desc);self.assertEqual(title,'تجميع أحداث MT | اختبار الحدث')
  self.assertNotIn('#sxb',title)
  self.assertLessEqual(len(title.encode('utf-16-le'))//2,100)

if __name__=='__main__':unittest.main()
