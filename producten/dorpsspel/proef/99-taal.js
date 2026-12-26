// Alleen in de gratis proef: altijd Engels, geen taalknop. Zonder toetsenbord werkt het spel niet, dus dat staat er dan bij.
D.vertaalblad();
if (matchMedia('(pointer: coarse)').matches && !matchMedia('(any-pointer: fine)').matches) document.getElementById('uitleg').textContent = 'This one needs a computer with a keyboard. It won\'t work on a phone.';
