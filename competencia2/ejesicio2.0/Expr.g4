grammar Expr;

root : expr EOF;


expr: EOF;


IF: 'if';
ID: [A-Za-z]+;
Menos:'-';
NUM:[0-9]+;
WS: [ \t\r\n]+ -> skip;