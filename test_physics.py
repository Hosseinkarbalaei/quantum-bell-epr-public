import itertools,math,unittest
class TestQuantum(unittest.TestCase):
 def test_local_chsh(self):
  for a0,a1,b0,b1 in itertools.product((-1,1),repeat=4):
   self.assertEqual(abs(a0*b0+a0*b1+a1*b0-a1*b1),2)
 def test_quantum_chsh(self):
  a0,a1,b0,b1=0,math.pi/2,math.pi/4,-math.pi/4
  corr=lambda a,b:-math.cos(a-b)
  self.assertAlmostEqual(abs(corr(a0,b0)+corr(a0,b1)+corr(a1,b0)-corr(a1,b1)),2*math.sqrt(2))
 def test_malus(self):
  self.assertAlmostEqual(math.cos(0)**2,1);self.assertAlmostEqual(math.cos(math.pi/4)**2,.5);self.assertAlmostEqual(math.cos(math.pi/2)**2,0)
if __name__=='__main__':unittest.main()
