from setuptools import find_packages, setup

package_name = 'opercao_numeros'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='f-k-s',
    maintainer_email='nerdstar.felipe@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'num_a = opercao_numeros.num_a:main',
            'num_b = opercao_numeros.num_b:main',
            'op = opercao_numeros.operador:main',
            'analise = opercao_numeros.analise_operacao:main',
        ],
    },
)
