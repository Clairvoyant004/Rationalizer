def FinalRation(inp):
        realinput = str(inp)
        if len(realinput) == 4:
            if realinput[1] != '0':
                return realinput[0] + '.' + realinput[1] + 'K'
            else:
                return realinput[0] + 'K'
        elif len(realinput) == 5:
            return realinput[0] + realinput[1] + 'K'
        elif len(realinput) == 6:
            return realinput[0] + realinput[1] + realinput[2] + 'K'
        elif len(realinput) == 7:
            if realinput[1] != '0':
                return realinput[0] + '.' + realinput[1] + 'M'
            else:
                return realinput[0] + 'M'
        elif len(realinput) == 8:
            return realinput[0] + realinput[1] + 'M'
        elif len(realinput) == 9:
            return realinput[0] + realinput[1] + realinput[2] + 'M'
        elif len(realinput) == 10:
            if realinput[1] != '0':
                return realinput[0] + '.' + realinput[1] + realinput[2] + 'B'
            else:
                return realinput[0] + 'B'
        elif len(realinput) == 11:
            return realinput[0] + realinput[1] + 'B'
        elif len(realinput) == 12:
            return realinput[0] + realinput[1] + realinput[2] + 'B'
        elif len(realinput) == 13:
            if realinput[1] != '0':
                return realinput[0] + '.' + realinput[1] + realinput[2] + realinput[3] + 'Q'
            else:
                return realinput[0] + 'Q'
        else:
            return "We do not have up to that level, calm down boss!"

def Rationalizer(input):
    realinput = str(input)
    if len(realinput) < 4:
        return realinput
    elif len(realinput) >= 4 and realinput[0] == '0':
        drealinput = realinput.replace('0','')
        ans = FinalRation(drealinput)
        return ans
    else:
        ans = FinalRation(realinput)
        return ans
inp = input("What is your value? ")
print(Rationalizer(inp))