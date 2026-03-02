def nanana_batman():
    """
    Understand:
    
        # I - inputs
            x: int - The number oftemes we hsould print "na" before "batman"

        # O - Outputs
            None

        # C - Constaints
            Do not use *

        # E - Edge cases and examples
            x = 0
            x < 0
            type(x) != 'int' (input validation --> required)

            
    Plan:
        Key idea: intitialize a prefix variable and add to it "na" x times. Then,
        appedn to "batman" and print the string.

        Steps:
            x < 0:
                return "Invalid input: x must be a non-negative integer"
            x == 0:
                print("batman")
            type(x) != 'int':

                Initialize prefix var to empty string
                for i in range(x):
                add "na" to prefix (eg. "nanananana")
                Append "batman" to prefix (eg. "nanananana" + "batman")
                Print the result

    Impelement:
    """





def reverse_sentece(sentence):
    if type(sentence) != 'str':
        return "Invalid input: sentence must be a string"


    for i in range(sentence):

   

