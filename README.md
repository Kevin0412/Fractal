# Fractal
I wrote this code when I was bored.There are videos output by some of these programs on bilibili https://www.bilibili.com/video/BV1LQ4y127S2/. 
我无聊时写的代码。程序输出的一些视频在b站上有。

## Automatically rendered gallery / 自动渲染

[![Render gallery](https://github.com/Kevin0412/Fractal/actions/workflows/render-gallery.yml/badge.svg)](https://github.com/Kevin0412/Fractal/actions/workflows/render-gallery.yml)

![Fractal formulas](docs/generated/gallery.webp)

A bounded, vectorized headless adaptation of the seven iteration formulas documented below, with Julia parameter 0.75i and a new palette. Original experimental branches are preserved. Individual PNGs are in the [workflow artifacts](https://github.com/Kevin0412/Fractal/actions).

Mandelbrot_set:*Zn+1=(Zn)^2+C*
julia:*Zn+1=(Zn)^2+C*
boat:*Zn+1=(abs(ReP(Zn))+abs(ImP(Zn))\*i)^2+C*
negarg:*Zn+1=(-ReP(Zn)+ImP(Zn)\*i)^2+C*
absimag:*Zn+1=(ReP(Zn)+abs(ImP(Zn))\*i)^2+C*
absreal:*Zn+1=(abs(ReP(Zn))+ImP(Zn)\*i)^2+C*
argabsreal:*Zn+1=(abs(ReP(Zn))-ImP(Zn)\*i)^2+C*
