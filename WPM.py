import curses
from curses import wrapper

def main(stdscr):
    lightGreen = curses.init_color(4, 171, 253, 114)
    curses.init_pair(1, curses.COLOR_BLACK, curses.COLOR_GREEN)
    curses.init_pair(2, curses.COLOR_WHITE, curses.COLOR_CYAN)
    curses.init_pair(3, curses.COLOR_RED, curses.COLOR_GREEN)

    stdscr.clear()
    stdscr.addstr("YOOO!!\n", curses.color_pair(1))
    stdscr.addstr("YOOO!!\n", curses.color_pair(2))
    stdscr.addstr("YOOO!!\n", curses.color_pair(3))
    stdscr.refresh()
    stdscr.getkey()
    
wrapper(main)
