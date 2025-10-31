class Outer_class:
    def __init__(self):
        self.name = "Emil"
    class Inner_class:
        def __init__(self, outer, poo):
            self.outer = outer
            self.poo = poo

        def display(self):
            print(f"Outer class name: {self.outer.name}")

        class double_In:
            def __init__(self, inner, excrement):
                self.inner = inner
                self.excrement = excrement
            def display(self):
            	print(f"name: {self.inner.outer.name} poo: {self.inner.poo} exc: {self.excrement}")


Outer_Obj = Outer_class()
Outer_Obj.name = "fart"

Inner_Obj = Outer_Obj.Inner_class(Outer_Obj, poo = "Hot")

Double_In_Obj = Inner_Obj.double_In(Inner_Obj, excrement = "Wet")

Inner_Obj.display()
Double_In_Obj.display()