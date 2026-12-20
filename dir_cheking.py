
import inspect
from google import genai

# Filter out private/internal attributes and look at main components
essentials = [name for name in dir(genai.Client) if not name.startswith("_")]
print(essentials)
# Filter out private/internal attributes and look at main components
essentials = [name for name in dir(genai) if not name.startswith("_")]
print(essentials)

# # List all available modules, classes, and attributes in genai
# print(dir(genai))

# # 1. Find the file path where the class/function is defined using inspect module
# print(inspect.getfile(genai.Client))

# # 2. View the actual source code of the class using inspect module
# print(inspect.getsource(genai.Client))

# # [alt + 12 -- we can double click on the module,functionand then press these keys , it will directlt
#  # take us to the function/module without the need of inspect module]

#  #this is the way to see the documentaion or the purpose of client functions/classes
# print(genai.Client.__doc__)


# # this is the wrong ways
# help(genai.Client)  #or
# help(genai)

#wrong way
# Prints a clean interactive list of functions available under models
# help(genai.models)

# #all below are valid
# import math
# print(dir(math))
# help(math.sqrt)
# print(math.__doc__)
# print(math.sqrt.__doc__)




