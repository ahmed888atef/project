from setuptools import setup

package_name = 'fleet_system'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ahmed',
    maintainer_email='you@example.com',
    description='Fleet system nodes',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'vehicle_node = fleet_system.vehicle_node:main',
            # add other nodes here, e.g.
            # 'task_manager = fleet_system.task_manager:main',
            # 'traffic_controller = fleet_system.traffic_controller:main',
        ],
    },
)