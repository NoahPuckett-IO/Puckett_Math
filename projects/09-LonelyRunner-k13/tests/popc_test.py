import numpy as np, numba as nb, time
from numba.extending import intrinsic
from numba.core import types, cgutils
from llvmlite import ir
@intrinsic
def hwpopc(typingctx, x):
    sig = types.uint64(types.uint64)
    def codegen(context, builder, signature, args):
        fnty = ir.FunctionType(ir.IntType(64), [ir.IntType(64)])
        fn = cgutils.get_or_insert_function(builder.module, fnty, 'llvm.ctpop.i64')
        return builder.call(fn, args)
    return sig, codegen
import sys; sys.path.insert(0,'.')
from lrc import popc
@nb.njit
def s1(a):
    t=0
    for x in a: t+=popc(x)
    return t
@nb.njit
def s2(a):
    t=0
    for x in a: t+=hwpopc(x)
    return t
a=np.random.default_rng(0).integers(0,2**63,size=10_000_000,dtype=np.int64).astype(np.uint64)
print(s1(a[:10]),s2(a[:10]))
t=time.time();r1=s1(a);t1=time.time()-t;t=time.time();r2=s2(a);t2=time.time()-t
print(r1==r2,t1,t2)
