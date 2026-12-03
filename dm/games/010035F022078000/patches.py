# PEANUTS: DRAGON BALL: Sparking! ZERO (010035F022078000): 60 fps patch for base 1.0.0 (v0), keyed by NSO build ID.
CUTS = {
  # v0 1.0.0 main: bypass UEngine::bUseFixedFrameRate (bit 6 of [GEngine+0x9c4]) in UEngine::UpdateTimeAndHandleMaxTickRate
  # and in all 6 Spike Chunsoft fixed-frame-rate checks so both engine tick and battle timing take the 60.0f (1/60s) path.
  '764daf48e0d3500e369c1baffa5159d6': [
  ],
}

BINDING = [
    {
        'what': '60 fps: bypass UEngine::bUseFixedFrameRate (bit 6 of [GEngine+0x9c4]) in engine tick and battle step',
        'now': 'build',
        'goal': 'unreviewed',
        'purpose': 'frame rate',
        'checked': 'v0 main (764daf48e0d3500e369c1baffa5159d6): all 11 bit-6 checks on [GEngine+0x9c4] verified on Android (60 fps at 1.00x battle clock speed)',
        'why': 'DefaultEngine.ini enables bUseFixedFrameRate=True with FixedFrameRate=30.0; bypassing all 11 bit-6 checks routes both UpdateTimeAndHandleMaxTickRate and the 60 Hz battle step onto the native 60 fps path',
    },
]
