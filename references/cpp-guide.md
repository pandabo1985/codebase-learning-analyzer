# C / C++ 观察指南

## 先看这些文件

- `CMakeLists.txt` (CMake)
- `Makefile` (Make)
- `meson.build` (Meson)
- `src/`, `include/`
- `*.h`, `*.hpp` (头文件)

## 常见入口

- `int main()` 函数
- 可执行 target (CMake)
- 库导出的公共头文件

## 常见边界线索

- `include/` 与 `src/` 分层
- 抽象接口与具体实现
- 编译选项和条件编译宏 (`#ifdef`, `#ifndef`)
- 命名空间划分

## 追流程时重点看

- 对象生命周期 (构造、析构)
- 资源管理 (RAII, 智能指针)
- 条件编译改变的路径
- 构建系统如何拼装模块
- 虚函数和多态调用

## C++ 特有观察点

- 智能指针 (`unique_ptr`, `shared_ptr`, `weak_ptr`)
- 移动语义 (`std::move`, 右值引用)
- 模板元编程
- 异常处理 (`try-catch`, RAII)
- 内存管理模式 (栈 vs 堆)
