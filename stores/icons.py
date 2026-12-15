"""Category icons: stroke-only paths on a ~20x20 grid around (0, 0).

One source for the site (template tag {% icon %}) and the banner generator (docs/design/make_banners.py).
"""
ICONS = {
    "kiyim": "M-8 -6L-3 -8Q0 -5 3 -8L8 -6L10 -1L6 0V8H-6V0L-10 -1Z",                       # shirt
    "poyabzal": "M-10 5V-3Q-7 -3 -5 0L1 1Q8 2 10 5ZM-10 5H10",                              # sneaker
    "texnika": "M-5 -9H5Q6 -9 6 -8V8Q6 9 5 9H-5Q-6 9 -6 8V-8Q-6 -9 -5 -9ZM-2 6H2",           # phone
    "kafe": "M-7 -4H6L5 6Q0 8 -6 6ZM6 -2Q10 -1 6 3M-3 -10Q-1 -8 -3 -6M1 -10Q3 -8 1 -6",       # cup + steam
    "sovg'a": "M-8 -3H8V8H-8ZM-9 -6H9V-3H-9ZM0 -6V8M0 -6Q-6 -12 -6 -7M0 -6Q6 -12 6 -7",      # gift
    "go'zallik": "M-3 -2H3V9H-3ZM-2 -2V-6H2V-2M-1 -6V-9H1V-6M6 4H10V9H6ZM7 4V1H9V4",           # perfume + lipstick
    "bolalar": "M0 -9Q6 -9 6 -3Q6 2 0 4Q-6 2 -6 -3Q-6 -9 0 -9ZM0 4L-1 6H1ZM0 6Q2 8 0 10",    # balloon
    "sumka": "M-8 -3H8L9 9H-9ZM-4 -3Q-4 -9 0 -9Q4 -9 4 -3",                                  # shopping bag
}
