import pickle

# Open the file in binary read mode
with open('your_model.pkl', 'rb') as file:
    data = pickle.load(file)

# Now `data` contains the unpickled Python object
print(data)
