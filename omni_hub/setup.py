from setuptools import setup, find_packages

with open('requirements.txt') as f:
	install_requires = f.read().strip().split('\n')

from omni_hub import __version__ as version

setup(
	name='omni_hub',
	version=version,
	description='The Omnichannel E-commerce & Marketing Hub',
	author='Akshay',
	author_email='akshay@example.com',
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
