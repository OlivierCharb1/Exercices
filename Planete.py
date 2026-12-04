import math
class Planete:
    def __init__(self, nom: str, masse:float, rayon : float, distance : float , periode : float):
        self.nom: str = nom
        self.masse: float = masse
        self.rayon: float = rayon
        self.distance: float = distance
        self.periode: float = periode

        self.gravite_terre: float = 9.81
        self.densite_terre: float = 5.51
        self.vitesse_liberation_terre: float = 11.2

    def gravite_surface(self):
        gravite= float ((self.gravite_terre * self.masse)/ self.rayon**2)
        return gravite

    def densite(self):
        dens= float((self.densite_terre * self.masse)/ (self.rayon**3))
        return dens

    def vitesse_liberation(self):
        vitesse= float(self.vitesse_liberation_terre * (math.sqrt(self.masse / self.rayon)))
        return vitesse

    def periode_annees(self):
       return self.periode/365.25

    def classifier(self):
        if self.rayon < 1.6 :
            classification="Tellurique"
        elif 1.6 <= self.rayon < 6:
            classification="Géante de glace"
        else:
            classification="Géante gazeuse"
        return classification

    def __str__(self):
        return f"Planète : {self.nom} ({self.classifier()})\nMasse et Rayon (terrestres): {round(self.masse,2)} / {round(self.rayon,2)} \nDistance (UA) et Période (jours): {round(self.distance,2)} / {round(self.periode,2)} \nGravité, Densité et Vitesse de libération : {round(self.gravite_surface(),2)} m/s² {round(self.densite(),2)} g/cm³ {round(self.vitesse_liberation(),2)} km/s"

nom=input("Nom de la planète : ")
masse=float(input("Masse de la planète : "))
rayon=float(input("Rayon de la planète : "))
distance=float(input("Distance de la planète : "))
periode=float(input("Période de la planète : "))

print("__________________________________________________")

carracteristique_planete=Planete(nom,masse,rayon,distance,periode)
print(carracteristique_planete)
