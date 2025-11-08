import colorama, inspect, sys

help(colorama)

def test():
    print('test')

for method in dir(colorama):
    print(method)


print(f"Callable: {callable(test)}")

print(f"has atr ssl: {hasattr(colorama, 'get')}")

print("Atr:")
print(getattr(colorama, '4234234', '589'))

print(f'Is module: {inspect.ismodule(colorama.sessions)}')
print(f'Is class: {inspect.isclass(colorama)}')
print(f'Is function: {inspect.isfunction(colorama.get)}')
print(inspect.getmodule(colorama.get))


print()
print(sys.executable)
print(sys.version)
print(sys.platform)
print(sys.modules)
print(sys.builtin_module_names)

