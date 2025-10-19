# Hangman intre calculator si cod – ghicirea cuvintelor in Python

## Descriere
Acest proiect este un joc tip hangman intre calculator si cod, calculatorul are un dictionar pentru ai usura putin munca de a ghici cautand cuvinte posibile pe care le are de ghicit, cod-ul ofera jocul/jocurile(cuvinte) pentru a ghicii. Rezultatul din cate incercari si daca a ghicit este scris in results/rezultate.txt

## Structura proiectului
Lab1/
├─ src/
│  └─ main.py
├─ data/
│  ├─ cuvinte_de-verificat.txt
│  └─ cuvinte_lb_romana.txt
├─ results/
│  └─ rezultate.txt
└─ docs/
   └─ prezentare.pptx

## Cum rulezi
Prin Pycharm run la main.py 
sau in terminal prin comanda urmatoare :: 
python src/main.py --input data/cuvinte_de-verificat.txt --output results/rezultate.txt --dict data/cuvinte_lb_romana.txt



## Dependente
- Nu sunt librarii externe necesare. Proiectul foloseste doar librariile standard Python (random, time, os).
