# main.py

import create_graph_from_input
import generate_single_color_hyperedges


def main():
    print(' ')
    print('Main program is starting')

    generate_single_color_hyperedges.generate_hyperedges(create_graph_from_input.create_graph())

if __name__ == "__main__":
    main()