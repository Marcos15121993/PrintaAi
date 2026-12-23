# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['f:/Meu Drive/DEV/PrintaAI/instalador.py'],
    pathex=[],
    binaries=[],
    datas=[('f:/Meu Drive/DEV/PrintaAI/dist/PrintaAi.exe', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Instalar_PrintaAi_1.2.4',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    version='f:/Meu Drive/DEV/PrintaAI/build/versao_instalador.txt',
    icon=['f:/Meu Drive/DEV/PrintaAI/build/printaai.ico'],
)
