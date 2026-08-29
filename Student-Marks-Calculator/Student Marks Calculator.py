# Simple Student Marks Calculator and Percentage Checker
print('----Student Marks Calculator----')
studentname = (input('What is Your Name?'))
sub1 = int(input('Your Score in English?'))
sub2 = int(input('Your Score in Math?'))
sub3 = int(input('Your Score in Computer?'))
total = (sub1+sub2+sub3)
percentage = (total/300*100)

print('Hi Your Name is' , studentname)
print('Your Total Numbers are', total)
print('Your Percentage is: ', percentage,'%')

                 