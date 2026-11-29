# PEANUTS begin: MY HERO ONE'S JUSTICE 2 Android support
# PEANUTS: MHA2 build-specific jump tables.
"""MY HERO ONE'S JUSTICE 2 build-specific jump tables."""

JUMP_TABLES = {
    '29e1cd0fbb24697e379da855ca5c367b': {
        0x1c58cac: (
            0x58228a8,
            [
                0x1c58cb0,
                0x1c58cbc,
                0x1c58cc8,
                0x1c58cd4,
                0x1c58ce0,
            ],
        ),
    },
}

BINDING = [{
    'what': 'Offset jump table at main+0x1c58cac',
    'now': 'build',
    'goal': 'unreviewed',
    'purpose': 'runtime',
    'why': 'Automatic jump-table recognition does not resolve this dispatch.',
}]
# PEANUTS end
