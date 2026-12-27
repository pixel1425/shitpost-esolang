$ Adds two numbers together using the stack
; @ !     $ Read first number, push to stack, reset cell
;         $ Read second number into cell 0
> # <     $ Pop first number into cell 1
[->+<]    $ Add cell 0 to cell 1
> :       $ Print the result
