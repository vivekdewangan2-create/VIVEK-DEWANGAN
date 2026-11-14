\# Project Title - Parking Management System 





\# Student Details:

Name: "Vivek Dewangan" 

ERP ID: "RU-26-02491"

Section: "1C"





\# Problem Statement: Build a console parking system for a small lot where vehicles are parked in numbered slots, removed on exit, and charged according to the vehicle type and the parking time Language: Python 3 Concepts: Lists, Dictionaries, Conditions, File Handling Note: The lot has 5 slots. Rates: car Rs.20 per hour, bike Rs.10 per hour, Hours are rounded up and the minimum charge is 1 hour. Data is saved in parking.txt. Menu: 1 Entry, 2 Exit, 3 Status. Each test case starts with an empty lot unless stated.





1\. Project Summary:



The Parking Management System is a Python 3-based console application designed to manage parking spaces for a small parking lot with five slots. It allows users to park vehicles, remove vehicles when they exit, and check the current parking status. The system calculates parking fees based on vehicle type and parking duration, with a minimum charge of one hour. It also uses file handling to save parking information so that the data is maintained even after the program is closed. This project helps make parking management simple, organized, and efficient.





2\. Main Actions a User Can Perform:



Vehicle Entry: Enter a vehicle number and select its type (car or bike). The system assigns an available parking slot.



Vehicle Exit: Enter the vehicle number and parking hours. The system calculates the parking fee and frees the parking slot.



Parking Status: View all five parking slots and check which slots are occupied or free.



Fee Calculation: Automatically calculate parking charges according to vehicle type and parking duration.



Data Storage: Save and load parking information using the parking.txt file.



Exit Program: Close the Parking Management System.





3\. File Name and Command to Run:



Python file name:



parking\_management.py



Command to run in the VS Code terminal:

python parking\_management.py 



Required files:

Parking\_Management\_System/

│

├── parking\_management.py

└── parking.txt



Note: Parking.txt is automatically created when the first vehicle is successfully parked.

































