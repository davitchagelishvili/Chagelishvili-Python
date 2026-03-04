from typing import List

def task_algorithm(number,name : str, number_list : List[int]) -> List[int]:
    if number > 7 :
        print('Hello')

    if name == 'John':
        print('Hello, John')
    else:
        print('There is no such name')

    filtered_list = []
    for number in number_list:
        if number / 3 > 0 and number % 3 == 0:
            filtered_list.append(number)
    return filtered_list

if __name__ == '__main__':
    print('Please enter a number :')
    try:
        input_number = int(input())
    except ValueError:
        raise ValueError('Invalid Input : Please enter a number')
    print('Please enter a name :')
    input_name = input()
    receiving_input : bool = True
    list_input : str
    input_number_list : List[int] =[]
    print('Please enter a number into a list(one by one), press enter stop input :')
    while receiving_input:
        list_input = input()
        if list_input.isnumeric():
            input_number_list.append(int(list_input))
        else :
            receiving_input = False
    print(f'values entered are: number={input_number}, name={input_name}, number_list={input_number_list} \nresults:')
    result = task_algorithm(input_number,input_name ,input_number_list)
    print(f'elements that are multiples of 3 : {result} ')