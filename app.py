import yaml


def load(y):
    return yaml.safe_load(y)


def run(expr):
    return eval(expr)
