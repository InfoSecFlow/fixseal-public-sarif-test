import yaml


def load(y):
    return yaml.load(y)


def run(expr):
    return eval(expr)
