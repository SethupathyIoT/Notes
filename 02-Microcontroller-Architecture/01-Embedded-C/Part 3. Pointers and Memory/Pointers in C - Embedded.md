---
title: Pointers in C - Embedded
aliases: [Pointers]
type: c-topic
tags: [embedded, c-programming, pointers, memory]
part: 3
category: "Pointers and Memory"
status: done
difficulty: beginner
date: 2026-11-17
cssclasses: [lab-note]
---

# Pointers in C - Embedded

> [!abstract] Summary
> A pointer is a typed value used to refer to an object or function. Correct use depends on the pointed-to type, object lifetime, array bounds, alignment, and the target compiler's memory model. A pointer is not necessarily a plain integer address, and its size is not fixed by the C language.

## A first pointer

```c
#include <stddef.h>
#include <stdint.h>

int value = 7;
int *p = &value;  /* p points to value */
*p = 9;           /* writes value through p */
```

- `&value` produces a pointer to `value`.
- `int *p` declares a pointer that may point to an `int` object.
- `*p` accesses the pointed-to object when `p` is valid and correctly aligned.
- `p == NULL` means the pointer is not being used to refer to an object. It must not be dereferenced.

Initialize pointers before use. A pointer left uninitialized has an indeterminate value; reading or dereferencing it is not safe.

![[Attachments/pointer-memory.svg]]

## Pointers and arrays

In most expressions, an array expression is converted to a pointer to its first element. The array and the resulting pointer are different things:

```c
int samples[4] = {10, 20, 30, 40};
int *p = samples;                  /* points to samples[0] */
int third = p[2];                  /* same element as samples[2] */
size_t array_size = sizeof samples; /* full array size in C bytes */
size_t pointer_size = sizeof p;     /* pointer object's size in C bytes */
```

Do not substitute `sizeof p` for an array length. When an array is passed to a function, the parameter is a pointer; pass the element count separately.

Pointer arithmetic is defined within one array object and may form a pointer one element past its end. A scalar object behaves like an array of one element for this rule. The one-past pointer may be used as a loop endpoint, but must not be dereferenced. Never index beyond the array:

```c
size_t count = sizeof samples / sizeof samples[0];
for (size_t i = 0; i < count; ++i) {
    int item = samples[i];
    (void)item;
}
```

The caller must ensure `count` does not exceed the actual array length.

## Lifetime and dangling pointers

A pointer does not extend the lifetime of an object. Returning the address of an automatic local object leaves the caller with a dangling pointer:

```c
int *bad(void)
{
    int local = 5;
    return &local; /* invalid after this function returns */
}
```

Return a value, use storage whose lifetime is long enough, or let the caller provide the destination buffer. A pointer to dynamically allocated memory must not be used after it is freed. On a microcontroller, prefer a clear ownership rule and check whether allocation is appropriate for the system's memory and timing requirements.

## `const` and pointer declarations

```c
#include <stdint.h>

uint8_t buffer[4] = {0};
const uint8_t *read_only = buffer; /* may point elsewhere; do not modify through it */
uint8_t * const fixed_address = buffer; /* pointer cannot be reassigned */
const uint8_t * const fixed_read_only = buffer; /* neither reassignment nor write through pointer */
```

`const` restricts writes through that expression; it does not make the object globally immutable if another permitted alias can modify it. A pointer to `const` data is useful for lookup tables and input parameters. `sizeof` reports a size in C bytes, where a byte is `sizeof(char)`; on the MCU targets covered by these notes, a C byte is normally 8 bits.

`volatile` is a separate qualifier used when accesses must be observable to the implementation, such as for a memory-mapped register defined by the device toolchain. It does not make an access atomic, protect shared data, or replace a mutex/critical section.

## `void *`, object pointers, and function pointers

In standard C, an object pointer may be converted to `void *` and back to its original object-pointer type. A `void *` has no pointed-to object type, so convert it to an appropriate object-pointer type before dereferencing or doing typed pointer arithmetic. Function pointers are a separate category; portable C does not guarantee that a function pointer can be converted to `void *`.

```c
void *storage = &value;
int *int_pointer = storage; /* object pointer conversion in C */
```

Function pointers use the function's type:

```c
#include <stddef.h>

typedef void (*event_handler_t)(unsigned event);

void dispatch(event_handler_t handler, unsigned event)
{
    if (handler != NULL) {
        handler(event);
    }
}
```

Do not cast function pointers to object pointers to store them in generic data slots. Interrupt-handler declarations and callback calling conventions can also be compiler-specific.

## Alignment and type access

A pointer used to access an object must have a suitable type and alignment for that object. Casting an address to a different pointer type does not make the target object have that type. Reinterpreting an object's bytes through an incompatible type can violate C's effective-type/aliasing rules and can also fail on processors that require aligned accesses.

For a byte-level copy of an object representation, use `memcpy()` rather than type-punning through a cast. When parsing a communication frame, decode fields explicitly and validate the frame length before reading.

## Pointers to peripheral registers

Do not invent a register address or assume that every integer can safely be converted to a pointer. Use the MCU vendor's device header and reference manual, or the compiler's documented register-access mechanism. Register width, address space, access permissions, and required `volatile` qualification are device-specific. A `volatile` pointer alone does not establish that an address or access width is valid.

For example, a vendor header may define a register object or macro. Follow that header and the device reference manual rather than copying a cast from another MCU family.

## Pointer size is implementation-specific

The C language does not require all pointer types to have the same size, or require a pointer to fit in `int`. Check `sizeof` for the exact compiler and target, and read the compiler's ABI and memory-model documentation before storing, serializing, or comparing pointer representations.

This matters on Harvard and segmented MCUs. For example, Keil C51 generic pointers encode a memory-space selector as well as an address, while memory-specific pointers can have different sizes. [Keil C51 pointer storage guidance](https://www.keil.com/support/docs/1012.htm)

## Common errors

| Error | Why it fails | Safer approach |
|---|---|---|
| Dereference `NULL` or an uninitialized pointer | It does not designate a valid object | Initialize it and check before use |
| Keep a pointer after its object lifetime ends | The pointer is dangling | Return a value or use storage with an adequate lifetime |
| Read `array[length]` | It is one past the final element | Use indexes from `0` through `length - 1` |
| Assume a pointer is the same size as `int` | The target ABI can use different widths or address spaces | Use the correct pointer type and inspect the ABI |
| Cast a register address copied from another board | Address and access rules vary by device | Use the selected MCU's header and reference manual |
| Assume `volatile` prevents races | It does not guarantee atomicity or mutual exclusion | Use the required atomic operation or synchronization mechanism |
| Convert a function pointer to `void *` | ISO C does not guarantee this conversion | Keep function pointers in correctly typed function-pointer objects |

## References

- C language rules: [WG14 N1570, C11 committee draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf), especially clauses 6.2.4, 6.3.2.1, 6.3.2.3, and 6.5.
- Target-specific 8051 pointer representations: [Keil C51: Pointer Storage Size](https://www.keil.com/support/docs/1012.htm).

## Key Takeaways

- A pointer must refer to an object that is alive, correctly typed, and correctly aligned before it is dereferenced.
- Array bounds and object lifetimes still apply when using pointers.
- Pointer size and address spaces depend on the compiler and target.
- `volatile` does not provide atomicity or synchronization.
- Use device documentation and toolchain-defined register access for memory-mapped peripherals.

> [!question] Self-test
> 1. Why does `sizeof samples` differ from `sizeof p` in the example?
> 2. Why is a pointer to a local variable unsafe after its function returns?
> 3. What does `volatile` guarantee, and what does it not guarantee?
> 4. Why should code not assume a function pointer can be stored in `void *`?

## Related

- [[1.1.Data Types and Fixed-Width Integers]]
- [[1.2.Type Conversion and Casting]]
- [[1.5.Functions in C]]
- [[Arrays in C]] · [[Strings in C]] · [[Memory-Mapped IO]]
- [[1.C Topics]] · [[Master Syllabus]]
