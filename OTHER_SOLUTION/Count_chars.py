text = """Mały pożytek to, że ja, król gnuśny, / Tu przy ognisku, tu pośród skał nagich, / Sędziwej żony towarzysz – wymierzam / Prawa nierówne dzikiemu plemieniu, / Które się krząta, je, śpi – lecz mnie nie zna. / Wędrowiec – spocząć nie umiem. Wypiję / Życie aż do dna...”
„Chodźcie, przyjaciele, / Nie jest za późno, by szukać nowego świata. / (...) / Mój synu, Telemach, / Któremu zostawiam berło i wyspę (...) / On wykonuje swoją pracę, ja swoją. / Tam leży port; statek napina żagle: / Tam ciemnieją ciemne, szerokie morza."""

"""
def count_chars(text):
    counters = {}
    for char in text:
        counters[char] = counters.get(char, 0) + 1
        #if char in counters:
            #counters[char] += 1
        #else:
            #counters[char] = 1
    return counters
"""

from collections import Counter

def count_chars(text):
    return Counter(text)
    
#result = sorted(count_chars(text).items())
result = count_chars(text).most_common(10)

for char, count in result:
    print(f"{repr(char)}: {count}")
