from ortools.sat.python import cp_model as sat

class reinesPrinter(sat.CpSolverSolutionCallback):

    def __init__(self, reines: list[sat.IntVar]):
        sat.CpSolverSolutionCallback.__init__(self)
        self.__reines = reines
        self.__nb_solutions = 0

    @property
    def nb_solutions(self) -> int:
        return self.__nb_solutions

    def on_solution_callback(self):
        print(
            f"Solution {self.__nb_solutions}, "
        )
        self.__nb_solutions += 1

        liste_reines = range(len(self.__reines))
        for i in liste_reines:
            for j in liste_reines:
                if self.value(self.__reines[i]) == j+1:
                    # There is a queen in column j, row i.
                    print("■", end=" ")
                else:
                    print("□", end=" ")
            print()
        print()

print("RESOLVEUR PROBLEMES DES N REINES")
print("Le problème des n reines consiste à placer un nombre n de reines, de sorte que sur un échiquier de n x n cases, aucune reine ne menace une autre.")

n = int(input("Saisissez le nombre de reines:  "))        #TODO: Input validation

# Initialisation du modèle.
modele = sat.CpModel()

# Contrainte d'existence: exactement n reines doivent être présentes.
# Contrainte de ligne: une reine par ligne.
# Ces deux contraintes peuvent être satisfaites en utilisant un tableau dont l'index représentera une ligne
reines = [modele.new_int_var(1, n, f"y_{i+1}") for i in range(n)]

# Contrainte de colonne: au plus une reine par colonne.
# Satisfaite en empêchant la liste d'avoir deux valeurs identiques, les valeurs représentant la position dans la colonne
modele.add_all_different(reines)

# Contrainte de diagonales: au plus une reine par diagonale.
for r1 in range(n):
    for r2 in range(r1 + 1, n):
        lignes_distance = r2 - r1
        colonnes_distance = reines[r1] - reines[r2]
        modele.add(lignes_distance != colonnes_distance)
        modele.add(lignes_distance != -colonnes_distance)

# Solve the model.
solver = sat.CpSolver()
solution_printer = reinesPrinter(reines)
solver.parameters.enumerate_all_solutions = True
solver.solve(modele, solution_printer)

# Statistics.
print("\nStatistics")
print(f"  solutions found: {solution_printer.nb_solutions}")
