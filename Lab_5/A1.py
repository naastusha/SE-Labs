text = "Падал (куда он там падал) прошлогодний (значит очень старый) снег (а почему не дождь) () (())."
def clean_text(text):
    while '(' in text:
        ind1 = text.rfind('(')
        ind2 = text.find(')', ind1)
        if ind2 == -1:
            break
        text = text.replace(text[ind1:ind2 + 1], '')
    return text
print (clean_text(text))