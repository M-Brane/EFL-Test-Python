# create_graph_from_input.py

# import sys


def create_graph():
    given_hyperedges_input_list = []
    given_hyperedges_list = []
    n = 0

    running = True

    try:
        print('\033[1m\033[4mSingle-Color Hyperedge Construction Algorithm for the EFL Conjecture\033[0m')
        print(' ')
        inputted_number_of_hyperedges = input('Enter the number (as a number) of hyperedges in the trial EFL graph: ')
        n = int(inputted_number_of_hyperedges)
        print('You entered: n = ', str(n) + '.')
        print(' ')
        print('This program accepts hyperedges inputted as space-delimited, integer-valued vertices (e.g., 1 2 3).')
        print('Identical vertex values should only be repeated for vertices that lie in intersections of hyperedges.')
        print(' ')
        print('\033[1mVERY IMPORTANT:\033[0m')
        print('To avoid squandering free vertices (i.e., vertices that only lie in a single hyperedge), ensure that you enter those as the last vertices for each hyperedge.')
        print('For example, for n = 5, if vertices 4 and 5 only belong to a single hyperedge, you would enter that hyperedge as:  1 2 3 4 5.')
        print(' ')
        print('Further optimization will result from entering shared vertices in the same index of each containing hyperedge, as frequently as possible.')
        print('So, for example, if vertex v1 belongs to both the first hyperedge and the second hyperedge that you enter, then attempt to enter v1 in position x for both hyperedges.')
        print('This program will create its own labels for the hyperedges that you enter (e.g., "H1").')
        print(' ')
        print('Following these guidelines, now enter ' + str(n) + ' hyperedges, either by entering ' + str(n) + ' vertices, one at a time, or by pasting all ' + str(n) + ' at once.')
        print('This program will display the hyperedge that it recorded from your entry and then will prompt you to add the next hyperedge.')
        print('After all ' + str(n) + ' hyperedges have been added, the program will display a list of all the hyperedges that you entered for the current EFL graph under test.')
        print(' ')
        print('If you want to stop the program while it is running on your Windows computer, type Ctrl+C.')
        print('If you stop the program, or if you want to run it again, but with only slightly different input, then you may want to first type the hyperedge vertices in a separate document,')
        print('so that you can copy/paste the input again, to initiate future executions of this program.')
        print(' ')
        print('The concept behind this program is that, for any EFL graph that you enter, the program will generate n "single-color" hyperedges, meaning that for each of these n program-generated ')
        print('hyperedges, a single color could be assigned to all vertices within that hyperedge, resulting in a good coloring of the entire EFL graph that you entered.')
        print(' ')

    except ValueError:
        print('Invalid input. Please enter a valid number for n.')

    # The following is a sample input for n = 7.  This is an edge case, requiring adherence to the "free vertex last" entry rule,
    # as well as programmatic adherence to the dynamic ordering of consideration of given hyperedges from which to select candidate vertices
    # for construction of single-color hyperedges (this dynamic ordering is explained in the generate_single_color_hyperedges.py module).
    # Failure to follow these rules will result in failure to find a proper EFL coloring for the following EFL graph:
    # 12 13 14 15 16 17 f1
    # 12 23 24 25 26 27 f2
    # 13 23 34 35 36 37 f3
    # 14 24 34 45 46 47 f4
    # 15 25 35 45 56 57 f5
    # 16 26 36 46 56 67 f6
    # 17 27 37 47 57 67 f7

    for i in range(n):
        if running:
            try:
                raw_user_input_hyperedge = input('Enter a hyperedge containing ' + str(n) + ' vertices (e.g., 1 2 3...' + str(n) + '): ')
                # hyperedge = 'Hyperedge H' + str(i + 1) + ':  ' + ''.join(raw_user_input_hyperedge)
                hyperedge = 'Hyperedge H' + str(i + 1) + ':  ' + raw_user_input_hyperedge
                print(hyperedge)
                given_hyperedges_input_list.append(hyperedge)
                user_input_hyperedge = list(raw_user_input_hyperedge.split())
                given_hyperedges_list.append(user_input_hyperedge)
                if i == n - 1:
                    print(' ')
                    print('The EFL graph you entered is:')
                    for e in range(n):
                        print(given_hyperedges_input_list[e])

                    running = False

            except ValueError:
                print('Invalid input: Please enter a valid hyperedge, containing ' + str(n) + ' integer-valued vertices.')

    print('Internal, programmatic creation of the EFL graph that you entered has now been completed.')
    return n, given_hyperedges_list