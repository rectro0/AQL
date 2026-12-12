from abc import ABC, abstractmethod


class Hardware(ABC):

    
    @abstractmethod
    def cook_temp(self ) -> float:
        "checks the temperture of the pot "

    @abstractmethod
    def set_heater(self , power_w :float ) -> None:
        "heat the pot to 240c°"

    @abstractmethod
    def check_light(self , on : bool) -> None:
        "check the light of operation"
    @abstractmethod
    def show_remaining(self , time : float | None)-> None:
        "return the remaining time "
    @abstractmethod 
    def sound(self ) -> None:
        "signal the end of operation" 
    @abstractmethod
    def pot_present(self) -> bool:
        "checks for pot "  

class SimulatedHardware(Hardware):
    def __init__(self, ambient=25.0, max_temp=140.0, heat_capacity=800.0,
                 loss_coeff=1.2, pot=True, max_power=250.0):
        self.ambient = ambient
        self.max_temp = max_temp
        self.heat_capacity = heat_capacity  # °C
        self.loss_coeff = loss_coeff    #W / °C    
        self.max_power = max_power # 240w
        self.temp = ambient
        self.pot = pot