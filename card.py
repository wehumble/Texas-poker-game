class card():
    # Changed __Init__ to __init__ (must be lowercase)
    def __init__(self, suite, rank):
        acceptedRanks = ["A", "K", "Q", "J", "10", "9", "8", "7", "6", "5", "4", "3", "2"]
        # Changed to uppercase to match your .upper() logic later
        acceptedSuites = ["HEARTS", "DIAMONDS", "CLUBS", "SPADES", "JOKER"]

        if not isinstance(suite, str):
            raise TypeError(f"Suite expected to be a string, got {type(suite).__name__}")

        if not isinstance(rank, str):
            raise TypeError(f"Rank expected to be a string, got {type(rank).__name__}")

        suiteUpper = suite.upper()
        rankUpper = rank.upper()

        if rankUpper not in acceptedRanks:
            raise TypeError(f"Added rank not in rank list {acceptedRanks}")
                        
        if suiteUpper not in acceptedSuites:
            raise TypeError(f"Added suite not in suite list {acceptedSuites}")
        
        # Consistent attribute naming
        self.rank = rankUpper
        self.suite = suiteUpper
  
    def printCard(self):
        print("Rank:", self.rank)
        print("Suite:", self.suite)
        
if __name__ == "__main__":
    # Changed Suite= to suite= to match the __init__ parameter
    card1 = card(suite="joker", rank="A")
    card1.printCard()
    
    card2 = card(suite="Clubs", rank="3")
    card2.printCard()            
