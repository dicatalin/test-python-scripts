# test_calculator.py
import unittest
from calc_tva import calculeaza_tva, pret_total

class TestCalculator(unittest.TestCase):

    def test_calculeaza_tva_corect(self):
        # Verificăm dacă pentru 100 lei, TVA-ul e 19 lei
        rezultat = calculeaza_tva(100)
        self.assertEqual(rezultat, 19.0)

    def test_pret_total_corect(self):
        # Verificăm dacă 100 + 19% = 119
        self.assertEqual(pret_total(100), 119.0)

    def test_pret_negativ_arunca_eroare(self):
        # Verificăm dacă funcția crapă intenționat la numere negative
        with self.assertRaises(ValueError):
            calculeaza_tva(-10)

if __name__ == '__main__':
    unittest.main()