# Numerical Python and Matplotlib
from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
    document.getElementById('output').innerHTML = " "


    days = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
    students_present = np.array([27, 23, 25, 26, 23, 27, 24])
    sample_graph = plt.plot(days, students_present)
    plt.show(sample_graph)


    plt.title("Donuts Sold")  # adding the graph title
    plt.xlabel("Days")  # adding the x label
    plt.ylabel("Number of Boxes")  # adding the y label

    plt.show(sample_graph)
    plt.title('Students Present')
    plt.xlabel('Days')
    plt.ylabel('Students')
