# -*- coding: utf-8 -*-

name = 'tk_substancepainter'

version = '1.0.1'

description = "Shotgrid community Substance Painter Engine"

authors = ['Shotgrid Community']

plugin_for = ['tk_core']

build_command = "J:/tools/bin/rezutils/fdeploy_rez.bat {install}"

requires = [
    '~python-2.7+<4',
    '~tk_core'
]

def commands():
    import os
    global env
    
    env.PYTHONPATH.append('{root}/python')
    env.SUBSTANCE_PAINTER_PLUGINS_PATH.append('{root}')
    # env.NUKE_PATH.append("{root}/classic_startup")
    # env.HIERO_PLUGIN_PATH.append("{root}/classic_startup")

uuid = 'tk_substancepainter'
