import unittest,runpy
m=runpy.run_path("variants/95/model.py")
class Test95(unittest.TestCase):
    def test_fit(self):
        self.assertLess(m["envelope"](),310)
    def test_quad(self):
        self.assertEqual(m["coupled_delta"](-30,[1]*4),(-30,)*4)
    def test_link(self):
        self.assertEqual(m["coupled_delta"](30,[1,0,1,0]),(30,0,30,0))
    def test_interlock(self):
        for kwargs in [{"carrier_locked":False},{"motors_enabled":True}]:
            with self.assertRaises(ValueError):
                m["coupled_delta"](30,[1]*4,**kwargs)
    def test_torque(self):
        self.assertAlmostEqual(m["ideal_torque"](),.07921)
