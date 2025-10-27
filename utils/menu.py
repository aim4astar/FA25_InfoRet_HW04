from utils.printer import Printer

def selectionMenu(invertedIndex, collectiveFreq, queriesDict, searchResults, Config):
    selection = int(input("1. Print Inverted Index\n2. Print size of Inverted Index\n3. Print Top N Frequent Terms\n4. Print Search Results\nPlease enter your choice (1-4): \n"))

    if selection == 1:
        Printer.printInvertedIndex(invertedIndex)
    elif selection == 2:
        Printer.printFileSize(Config.outputPath)
    elif selection == 3:
        n = int(input("\nHow many top frequent terms would you like to display?(1-100): \n"))
        if n < 1 or n > 100:
            print("Invalid input. Please enter a number between 1 and 100.")
        else:
            Printer.printCollectiveFrequencies(collectiveFreq, n)
    elif selection == 4:
        Printer.printSearchResults(queriesDict, searchResults)
    else:
        print("Invalid selection. Please choose a number between 1 and 4.")