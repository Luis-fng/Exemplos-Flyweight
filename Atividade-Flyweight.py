class Veiculo:
    def __init__(self, marca, modelo, cor):
        self.marca = marca
        self.modelo = modelo
        self.cor = cor

    def exibir_dados(self, placa, vaga):
        print(f"Veículo: {self.marca} {self.modelo} ({self.cor}) | "
              f"Placa: {placa} | Vaga: {vaga}")


class FabricaVeiculo:
    _lista_veiculos = {}

    @classmethod
    def obter_veiculo(cls, marca, modelo, cor):
        chave = (marca, modelo, cor)

        if chave not in cls._lista_veiculos:
            print(f"--- Novo Flyweight criado: {marca} {modelo} {cor} ---")
            
            cls._lista_veiculos[chave] = Veiculo(
                marca,
                modelo,
                cor
            )

        return cls._lista_veiculos[chave]


fabrica = FabricaVeiculo()

v1 = fabrica.obter_veiculo("Toyota", "Corolla", "Prata")
v2 = fabrica.obter_veiculo("Toyota", "Corolla", "Prata")
v3 = fabrica.obter_veiculo("Honda", "Civic", "Preto")
v4 = fabrica.obter_veiculo("Volkswagen", "Gol", "Branco")
v5 = fabrica.obter_veiculo("Honda", "Civic", "Preto")

print("\n--- Exibindo Veículos ---")

v1.exibir_dados("ABC1234", 12)
v2.exibir_dados("XYZ9876", 18)
v3.exibir_dados("AAA1111", 22)
v4.exibir_dados("BBB2222", 5)
v5.exibir_dados("CCC3333", 40)

print(f"\nTotal de objetos Flyweight: {len(fabrica._lista_veiculos)}")