নিচে তোমার জন্য C Pointer-এর ওপর একটি শর্ট নোট দেওয়া হলো যা পরীক্ষার প্রিপারেশনে সাহায্য করবে।

## 📌 Key Concepts & Summary
*   **Pointer কি?**: Pointer হলো এক ধরণের স্পেশাল ভ্যারিয়েবল যা অন্য কোনো সাধারণ ভ্যারিয়েবলের ভ্যালু স্টোর করার বদলে ওই ভ্যারিয়েবলের **Memory Address** স্টোর করে রাখে।
*   **কেন দরকার?**: মেমোরি সরাসরি অ্যাক্সেস করার জন্য, Dynamic Memory Allocation করার জন্য এবং ফাংশনের মাধ্যমে ভ্যালু পাস (Call by Reference) করার জন্য Pointer ব্যবহার করা হয়।
*   **কিভাবে কাজ করে?**: কম্পিউটারের র‍্যামে (RAM) প্রতিটি ডাটার জন্য একটি ইউনিক লোকেশন বা অ্যাড্রেস থাকে। Pointer সেই অ্যাড্রেসটি হোল্ড করে রাখে, ফলে আমরা সরাসরি মেমোরি লোকেশন নিয়ে কাজ করতে পারি।

## 📐 Important Formulas / Definitions / Syntax
১. **Pointer Declaration**: ডাটা টাইপের পর একটি অ্যাস্টেরিস্ক (`*`) চিহ্ন দিয়ে পয়েন্টার ডিক্লেয়ার করতে হয়।
   *   Syntax: `data_type *pointer_name;`
   *   Example: `int *ptr;`

২. **Reference Operator (`&`)**: একে 'Address of' অপারেটর বলা হয়। এটি কোনো ভ্যারিয়েবলের মেমোরি অ্যাড্রেস খুঁজে বের করে।
   *   Example: `ptr = &var;` (var ভ্যারিয়েবলের অ্যাড্রেস ptr-এ স্টোর হলো)।

৩. **Dereference Operator (`*`)**: একে 'Value at' অপারেটর বলা হয়। পয়েন্টার যে অ্যাড্রেসটি হোল্ড করছে, সেই অ্যাড্রেসে থাকা আসল ভ্যালু দেখার জন্য এটি ব্যবহৃত হয়।
   *   Example: `printf("%d", *ptr);` (ptr যে অ্যাড্রেস পয়েন্ট করছে সেই ভ্যালু প্রিন্ট হবে)।

## ❓ Top 5 Expected Exam & Viva Questions (with Short Answers)

**১. What is a Pointer in C?**
**Ans:** Pointer is a variable that stores the memory address of another variable of the same data type.

**২. Difference between `&` and `*` operators?**
**Ans:** `&` (Address of) অপারেটর কোনো ভ্যারিয়েবলের মেমোরি অ্যাড্রেস রিটার্ন করে। আর `*` (Dereference) অপারেটর ওই অ্যাড্রেসে জমা থাকা একচুয়াল ডাটা বা ভ্যালু এক্সেস করতে সাহায্য করে।

**৩. What is a Null Pointer?**
**Ans:** যদি কোনো পয়েন্টারে কোনো ভ্যালিড অ্যাড্রেস অ্যাসাইন করা না থাকে এবং সেটিকে `NULL` দিয়ে ডিক্লেয়ার করা হয়, তবে তাকে Null Pointer বলে (যেমন: `int *ptr = NULL;`)। এটি মেমোরি ক্র্যাশ প্রতিরোধে ব্যবহৃত হয়।

**৪. Why are pointers used for Dynamic Memory Allocation?**
**Ans:** রান-টাইমে মেমোরি অ্যালোকেট করার জন্য (malloc, calloc ইত্যাদি ফাংশন ব্যবহার করে) পয়েন্টার দরকার হয়, কারণ এই ফাংশনগুলো মেমোরি ব্লকের স্টার্টিং অ্যাড্রেস রিটার্ন করে যা শুধুমাত্র একটি পয়েন্টারই স্টোর করতে পারে।

**৫. What will be the output of `int x=5; int *p=&x; printf("%d", *p);`?**
**Ans:** Output হবে `5`। কারণ `p` পয়েন্টারটি `x`-এর অ্যাড্রেস হোল্ড করছে এবং `*p` দিয়ে আমরা সেই অ্যাড্রেসের ভ্যালু (৫) কে প্রিন্ট করছি।