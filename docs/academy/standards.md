# Finding the right C or C++ standard

Start with the edition named in the course or project. The tables identify published editions a teacher might need, including historical ones. Availability in Klisson will depend on a tested compiler, standard library and target. [Proposed compatibility matrix](../architecture.md#language-standards-and-libraries)

## C publications

| Course label | Publication record |
| --- | --- |
| C90 | [ISO/IEC 9899:1990](https://www.iso.org/standard/17782.html) |
| C95, the amendment to C90 | [ISO/IEC 9899:1990/Amd 1:1995](https://www.iso.org/standard/23909.html) |
| C99 | [ISO/IEC 9899:1999](https://www.iso.org/standard/29237.html) |
| C11 | [ISO/IEC 9899:2011](https://www.iso.org/standard/57853.html) |
| C17, also called C18 | [ISO/IEC 9899:2018](https://www.iso.org/standard/74528.html) |
| C23 | [ISO/IEC 9899:2024](https://www.iso.org/standard/82075.html) |

WG14 publishes numbered working documents that learners can consult online. For example, a teacher discussing what happens when opening a file fails can point a C11 class to the description of `fopen` in N1570, clause 7.21.5.3. For C23 work, N3096 is a dated working draft. Label a cited copy with its document number and check the published wording for the edition being taught. [WG14](https://www.open-std.org/jtc1/sc22/wg14/) · [C11 draft N1570](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) · [C23 draft N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf)

## C++ publications

| Course label | Publication record |
| --- | --- |
| C++98 | [ISO/IEC 14882:1998](https://www.iso.org/standard/25845.html) |
| C++03 | [ISO/IEC 14882:2003](https://www.iso.org/standard/38110.html) |
| C++11 | [ISO/IEC 14882:2011](https://www.iso.org/standard/50372.html) |
| C++14 | [ISO/IEC 14882:2014](https://www.iso.org/standard/64029.html) |
| C++17 | [ISO/IEC 14882:2017](https://www.iso.org/standard/68564.html) |
| C++20 | [ISO/IEC 14882:2020](https://www.iso.org/standard/79358.html) |
| C++23 | [ISO/IEC 14882:2024](https://www.iso.org/standard/83626.html) |

WG21's editors' reports identify the working draft for a particular stage. For example, report N4951 names N4950 as the final working draft for C++23. An author introducing a feature can use the appropriate draft or paper to explain its history, then test the lesson against the exact compiler and library supplied to learners. [WG21](https://www.open-std.org/jtc1/sc22/wg21/) · [Editors' report N4951](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2023/n4951.html)

For terminology or syntax, record the language edition and clause. For a claim about a browser or desktop run, record the compiler, library, target and observed result. For a technique or exercise idea, also record the teaching reference. These notes let a later editor update one version of a lesson without changing its meaning for students using an earlier standard. [Content authoring and teaching references](authoring.md)
