def rgb(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"

# Basic colors
RED     = "\033[31m"
GREEN   = "\033[32m"
YELLOW  = "\033[33m"
#BLUE    = "\033[34m"
#BLUE    = rgb(50, 150, 255)
BLUE    = rgb(40, 167, 232)
MAGENTA = "\033[35m"
PURPLE  = rgb(124, 70, 152)
CYAN    = "\033[36m"
WHITE   = "\033[37m"
GRAY    = rgb(150, 150, 150)
RESET   = "\033[0m"  # Always reset after coloring

# Bright versions
BRIGHT_RED     = "\033[91m"
BRIGHT_GREEN   = "\033[92m"
BRIGHT_YELLOW  = "\033[93m"
BRIGHT_BLUE    = "\033[94m"
BRIGHT_MAGENTA = "\033[95m"
BRIGHT_CYAN    = "\033[96m"

# Styles
BOLD      = "\033[1m"
DIM       = "\033[2m"
UNDERLINE = "\033[4m"

def print_colored(txt, color, style=""):
    print(f"{color}{style}" + txt + f"{RESET}")
