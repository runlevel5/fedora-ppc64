%global spirv_headers_commit fb1379425b16e58dcbdda7be0f8604a7f5cdce78
%global spirv_tools_commit 340b4c41f92610d914abbf3754ba2354856a580f
%global directx_headers_commit 980971e835876dc0cde415e8f9bc646e64667bf7

# DXC is a fork of LLVM / Clang 3.7, too large and too old for LTO to be worth it
%global _lto_cflags %{nil}

# Upstream builds and tests with Clang
%global toolchain clang

Name:           directx-shader-compiler
Version:        1.10.2611
Release:        3%{?dist}
Summary:        DirectX Shader Compiler for HLSL to DXIL and SPIR-V

# NCSA: DXC (LLVM / Clang 3.7); Apache-2.0: SPIRV-Tools; MIT: SPIRV-Headers and
# DirectX-Headers; Apache-2.0 WITH LLVM-exception: the HLSL headers
License:        NCSA AND Apache-2.0 AND Apache-2.0 WITH LLVM-exception AND MIT
URL:            https://github.com/microsoft/DirectXShaderCompiler
Source0:        %{url}/archive/v%{version}/DirectXShaderCompiler-%{version}.tar.gz
Source1:        https://github.com/KhronosGroup/SPIRV-Headers/archive/%{spirv_headers_commit}/SPIRV-Headers-%{spirv_headers_commit}.tar.gz
Source2:        https://github.com/KhronosGroup/SPIRV-Tools/archive/%{spirv_tools_commit}/SPIRV-Tools-%{spirv_tools_commit}.tar.gz
Source3:        https://github.com/microsoft/DirectX-Headers/archive/%{directx_headers_commit}/DirectX-Headers-%{directx_headers_commit}.tar.gz

BuildRequires:  clang
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  python3

Provides:       dxc = %{version}-%{release}
# The submodules of the release, at the commits it pins
Provides:       bundled(llvm) = 3.7
Provides:       bundled(spirv-headers)
Provides:       bundled(spirv-tools)
Provides:       bundled(directx-headers)

%description
The DirectX Shader Compiler (DXC) compiles HLSL, the High Level Shader
Language, to DXIL for Direct3D 12 and to SPIR-V for Vulkan. It contains
the dxc command line compiler, the libdxcompiler library that implements
it, and the libdxil validator.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers of the DXC API (dxcapi.h), for programs that compile shaders
with libdxcompiler, and the HLSL headers shipped with DXC.

%prep
%autosetup -n DirectXShaderCompiler-%{version}
rmdir external/SPIRV-Headers external/SPIRV-Tools external/DirectX-Headers
tar -xf %{SOURCE1} -C external && mv external/SPIRV-Headers-%{spirv_headers_commit} external/SPIRV-Headers
tar -xf %{SOURCE2} -C external && mv external/SPIRV-Tools-%{spirv_tools_commit} external/SPIRV-Tools
tar -xf %{SOURCE3} -C external && mv external/DirectX-Headers-%{directx_headers_commit} external/DirectX-Headers

%build
# The version is taken from utils/version/version.inc, the source has no git
# history to generate it from, nor to query the commit info from (which runs
# git, not in the buildroot). The generated sources checked into the source
# are used as they are: regenerating them checks that they are identical,
# which fails when clang-format is not the version upstream formats them with.
# The LLVM / Clang libraries have cyclic dependencies, so they can only be
# static; %%cmake turns shared libraries on.
%cmake -G Ninja \
    -C cmake/caches/PredefinedParams.cmake \
    -DBUILD_SHARED_LIBS=OFF \
    -DCMAKE_SKIP_RPATH=ON \
    -DLLVM_LIBDIR_SUFFIX=64 \
    -DLLVM_APPEND_VC_REV=OFF \
    -DHLSL_ENABLE_FIXED_VER=ON \
    -DHLSL_SUPPORT_QUERY_GIT_COMMIT_INFO=OFF \
    -DHLSL_DISABLE_SOURCE_GENERATION=ON \
    -DHLSL_INCLUDE_TESTS=OFF \
    -DSPIRV_BUILD_TESTS=OFF \
    -DLLVM_INCLUDE_TESTS=OFF
%cmake_build --target dxc dxcompiler dxildll dxv

%install
install -Dpm 0755 %{__cmake_builddir}/bin/dxc-3.7 %{buildroot}%{_bindir}/dxc
install -Dpm 0755 %{__cmake_builddir}/bin/dxv-3.7 %{buildroot}%{_bindir}/dxv
# The libraries are unversioned: dxc and dxv load them with dlopen() by these names
install -Dpm 0755 %{__cmake_builddir}/lib64/libdxcompiler.so %{buildroot}%{_libdir}/libdxcompiler.so
install -Dpm 0755 %{__cmake_builddir}/lib64/libdxil.so %{buildroot}%{_libdir}/libdxil.so
# Symbolic link for its soname, brp-ldconfig does not create it on riscv64,
# where /usr/lib64 is not a default library directory of ldconfig
ln -s libdxil.so %{buildroot}%{_libdir}/libdxildll.so
mkdir -p %{buildroot}%{_includedir}/dxc
cp -p include/dxc/dxcapi.h include/dxc/dxcerrors.h include/dxc/dxcisense.h \
    include/dxc/dxcpix.h include/dxc/WinAdapter.h %{buildroot}%{_includedir}/dxc/
install -Dpm 0644 include/dxc/Support/ErrorCodes.h %{buildroot}%{_includedir}/dxc/Support/ErrorCodes.h
cp -pr tools/clang/lib/Headers/hlsl %{buildroot}%{_includedir}/hlsl
rm %{buildroot}%{_includedir}/hlsl/.clang-format

%check
# Compile a compute shader to DXIL (validated with libdxil) and to SPIR-V
cat > test.hlsl << 'EOF'
RWStructuredBuffer<float> Data : register(u0);
[numthreads(64, 1, 1)]
void main(uint3 id : SV_DispatchThreadID) { Data[id.x] = sqrt(Data[id.x]); }
EOF
export LD_LIBRARY_PATH=%{buildroot}%{_libdir}
%{buildroot}%{_bindir}/dxc --version
%{buildroot}%{_bindir}/dxc -T cs_6_0 -E main test.hlsl -Fo test.dxil
%{buildroot}%{_bindir}/dxv test.dxil
%{buildroot}%{_bindir}/dxc -T cs_6_0 -E main -spirv test.hlsl -Fo test.spv

%files
%license LICENSE.TXT ThirdPartyNotices.txt
%doc README.md
%{_bindir}/dxc
%{_bindir}/dxv
%{_libdir}/libdxcompiler.so
%{_libdir}/libdxil.so
%{_libdir}/libdxildll.so

%files devel
%{_includedir}/dxc/
%{_includedir}/hlsl/

%changelog
* Sat Dec 05 2026 Trung Lê <trung.le@ruby-journal.com> - 1.10.2611-3
- Create the soname symbolic link of libdxil.so, ldconfig does not on riscv64

* Sat Dec 05 2026 Trung Lê <trung.le@ruby-journal.com> - 1.10.2611-2
- Do not query the git commit info, git is not in the buildroot

* Fri Dec 04 2026 Trung Lê <trung.le@ruby-journal.com> - 1.10.2611-1
- Initial package
