
import numpy as np
import vice
import os

def oh_to_12pluslog(oh, solaro = vice.solar_z["o"], mo = 15.999, Xsun = 0.73):
	# return 12 + np.log10(mh / mo * solaro * 10**oh)
	return 12 + np.log10(solaro / (Xsun * mo)) + oh


def rgal_from_galcoords(l, b, d):
	x = d * np.cos(l * np.pi / 180) * np.cos(b * np.pi / 180) - 8
	y = d * np.sin(l * np.pi / 180) * np.cos(b * np.pi / 180)
	return np.sqrt(x**2 + y**2)
