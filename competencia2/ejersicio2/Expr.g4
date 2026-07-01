grammar Expr;

root : expr EOF;


expr: EOF;


IF: 'if';
ID: [A-Za-z]+;
BIG:'>';
NUM:[A-Za-z];
WS: [ \t\r\n]+ -> skip;