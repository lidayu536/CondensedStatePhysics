const assert = require('node:assert/strict');
const p = require('../assets/models.js');
const near=(a,b,tol=1e-10)=>assert.ok(Math.abs(a-b)<tol,`${a} != ${b}`);
let checks=0;
function check(name,fn){fn();checks++;console.log('PASS: '+name);}
check('tight-binding extrema, bandwidth and energy translation',()=>{near(p.band(0,1),-2);near(p.band(Math.PI,1),2);near(p.band(Math.PI,1)-p.band(0,1),4);near(p.band(.4,2,3)-p.band(.4,2,0),3);});
check('phonon translation mode, boundary and mass scaling',()=>{near(p.phonon(0,1,1),0);near(p.phonon(Math.PI,1,1),2);near(p.phonon(.7,1,4),p.phonon(.7,1,1)/2);near(p.phonon(1e-6,4,1)/1e-6,2,1e-9);});
check('Fermi zero-temperature limit, midpoint and thermal symmetry',()=>{assert.equal(p.fermi(-1,0),1);assert.equal(p.fermi(1,0),0);near(p.fermi(0,300),.5);near(p.fermi(.02,300)+p.fermi(-.02,300),1);near(p.fermi(p.KB*300,300),1/(Math.E+1));});
check('Landau minima, field bias and stability',()=>{near(p.landau(1,-1,0),-.25);near(p.landau(-1,-1,0),-.25);assert.ok(p.landau(1,-1,.2)<p.landau(-1,-1,.2));const eps=1e-5;assert.ok(p.landau(1+eps,-1,0)>p.landau(1,-1,0));});
check('SSH closing gap, isospectral swap and winding',()=>{near(p.ssh(Math.PI,1,1),0);near(2*p.ssh(Math.PI,.8,1.2),.8);for(const k of [0,.7,Math.PI])near(p.ssh(k,.5,1),p.ssh(k,1,.5));assert.equal(p.winding(.5,1),1);assert.equal(p.winding(1,.5),0);assert.equal(p.winding(1,1),null);});
check('finite diffraction normalization, periodicity, zeros and bounds',()=>{for(const n of [2,10,40]){near(p.diffraction(0,n),1);near(p.diffraction(2*Math.PI,n),1);near(p.diffraction(2*Math.PI/n,n),0);for(let q=-7;q<7;q+=.071){const i=p.diffraction(q,n);assert.ok(i>=0&&i<=1+1e-12);near(i,p.diffraction(-q,n));}}});
check('reported SI numerical examples',()=>{const e=1.602176634e-19,hbar=1.054571817e-34,m=9.1093837e-31,n=1e28;const kf=(3*Math.PI**2*n)**(1/3),ef=hbar**2*kf**2/(2*m)/e;near(ef,1.692532,1e-5);near(hbar**2/(2*e*(.3e-9)**2)/m,.42333,.001);const sigma=n*e**2*1e-14/m;near(sigma/1e6,2.81794,.001);});
console.log(`${checks} model and numerical check groups passed.`);
