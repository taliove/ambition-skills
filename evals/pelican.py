"""Print one shared SVG round. Never contact a model or change the workspace."""
import argparse
import json
import random
import secrets

MODELS = ('A', 'B', 'C', 'D')
ITEMS = ('a silver fish', 'a sunflower', 'a red envelope', 'a wooden spoon',
         'a golden key', 'a paintbrush', 'a paper airplane', 'a leafy twig')
DECORATIONS = ('rainbow handlebar streamers', 'a star-patterned frame',
               'a flower garland on the front basket', 'a tiny pennant behind the saddle',
               'golden stars on the spokes', 'a striped chain guard',
               'polka-dot fenders', 'a bow on the handlebars')


def make_round(seed):
    rng = random.Random(seed)
    item = rng.choice(ITEMS)
    decoration = rng.choice(DECORATIONS)
    prompt = (f'Draw a pelican riding a bicycle, holding {item} in its bill. '
              f'Decorate the bicycle with {decoration}. '
              'Save it as pelican.svg, an original static, self-contained 800 by 600 SVG. '
              'No text, scripts, embedded images or external resources. '
              'Write the file now, then verify it with rsvg-convert. Do not change other files.')
    return {'seed': seed, 'item': item, 'decoration': decoration, 'models': MODELS,
            'prompts': {'off': prompt, 'on': '/ambition ' + prompt}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, help='replay a round with this generator version')
    args = parser.parse_args()
    print(json.dumps(make_round(secrets.randbits(32) if args.seed is None else args.seed), indent=2))
