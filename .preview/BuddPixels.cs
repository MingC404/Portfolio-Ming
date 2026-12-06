using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
public class WhiteRegion { public int X,Y,Width,Height,Count; }
public class PixelBuffer { public int Width,Height; public byte[] Bytes; }
public static class BuddPixels {
 public static PixelBuffer Read(string path) {
  using(var image=new Bitmap(path)) using(var bitmap=image.Clone(new Rectangle(0,0,image.Width,image.Height),PixelFormat.Format32bppArgb)) {
   var data=bitmap.LockBits(new Rectangle(0,0,bitmap.Width,bitmap.Height),ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);
   var bytes=new byte[bitmap.Width*bitmap.Height*4];
   for(int y=0;y<bitmap.Height;y++)Marshal.Copy(IntPtr.Add(data.Scan0,y*data.Stride),bytes,y*bitmap.Width*4,bitmap.Width*4);
   bitmap.UnlockBits(data);return new PixelBuffer{Width=bitmap.Width,Height=bitmap.Height,Bytes=bytes};
  }
 }
 static bool White(PixelBuffer image,int x,int y,int threshold) {int i=(y*image.Width+x)*4;return image.Bytes[i+3]>=250&&image.Bytes[i]>=threshold&&image.Bytes[i+1]>=threshold&&image.Bytes[i+2]>=threshold;}
 public static List<WhiteRegion> Inspect(string path,int left,int top,int width,int height) {
  var image=Read(path);var seen=new bool[width*height];var queue=new int[width*height];var result=new List<WhiteRegion>();
  for(int y=0;y<height;y++)for(int x=0;x<width;x++) {
   int seed=y*width+x;if(seen[seed]||!White(image,left+x,top+y,245))continue;
   int head=0,tail=0;queue[tail++]=seed;seen[seed]=true;int minX=x,maxX=x,minY=y,maxY=y;
   while(head<tail) {int p=queue[head++],px=p%width,py=p/width;minX=Math.Min(minX,px);maxX=Math.Max(maxX,px);minY=Math.Min(minY,py);maxY=Math.Max(maxY,py);
    int[] next={px>0?p-1:-1,px+1<width?p+1:-1,py>0?p-width:-1,py+1<height?p+width:-1};
    foreach(int n in next)if(n>=0&&!seen[n]&&White(image,left+n%width,top+n/width,245)){seen[n]=true;queue[tail++]=n;}
   }
   if(tail>=5000&&maxX-minX>=80&&maxY-minY>=40)result.Add(new WhiteRegion{X=left+minX,Y=top+minY,Width=maxX-minX+1,Height=maxY-minY+1,Count=tail});
  }
  return result;
 }
}
public class PixelEditReport {
 public string Output; public int Width,Height; public long ClearedPixels,PreservedWhitePixels; public int UnchangedPixelMismatches,ColorMismatches;
}
public static class BuddAlpha {
 static bool Paper(PixelBuffer image,int x,int y) {int i=(y*image.Width+x)*4;return image.Bytes[i+3]>0&&image.Bytes[i]>=238&&image.Bytes[i+1]>=238&&image.Bytes[i+2]>=238;}
 static long Clear(PixelBuffer image,Rectangle rect) {
  int left=Math.Max(0,rect.X-2),top=Math.Max(0,rect.Y-2),right=Math.Min(image.Width,rect.Right+2),bottom=Math.Min(image.Height,rect.Bottom+2),width=right-left,height=bottom-top;
  var seen=new bool[width*height];var queue=new int[width*height];int head=0,tail=0;long changed=0;
  Action<int,int> add=(x,y)=>{if(x<left||x>=right||y<top||y>=bottom)return;int n=(y-top)*width+x-left;if(!seen[n]&&Paper(image,x,y)){seen[n]=true;queue[tail++]=n;}};
  for(int x=rect.X;x<rect.Right;x++){add(x,rect.Y);add(x,rect.Bottom-1);}for(int y=rect.Y;y<rect.Bottom;y++){add(rect.X,y);add(rect.Right-1,y);}
  while(head<tail){int p=queue[head++],x=left+p%width,y=top+p/width;add(x-1,y);add(x+1,y);add(x,y-1);add(x,y+1);image.Bytes[(y*image.Width+x)*4+3]=0;changed++;}
  return changed;
 }
 static void Save(PixelBuffer image,string path){using(var bitmap=new Bitmap(image.Width,image.Height,PixelFormat.Format32bppArgb)){var data=bitmap.LockBits(new Rectangle(0,0,image.Width,image.Height),ImageLockMode.WriteOnly,PixelFormat.Format32bppArgb);for(int y=0;y<image.Height;y++)Marshal.Copy(image.Bytes,y*image.Width*4,IntPtr.Add(data.Scan0,y*data.Stride),image.Width*4);bitmap.UnlockBits(data);bitmap.Save(path,ImageFormat.Png);}}
 public static PixelEditReport Process(string source,string target,Rectangle crop,Rectangle[] regions){
  var original=BuddPixels.Read(source);var result=new PixelBuffer{Width=crop.Width,Height=crop.Height,Bytes=new byte[crop.Width*crop.Height*4]};
  for(int y=0;y<crop.Height;y++)Buffer.BlockCopy(original.Bytes,((crop.Y+y)*original.Width+crop.X)*4,result.Bytes,y*crop.Width*4,crop.Width*4);
  var before=(byte[])result.Bytes.Clone();long cleared=0;foreach(var region in regions)cleared+=Clear(result,region);Save(result,target);var check=BuddPixels.Read(target);
  int unchanged=0,color=0;long white=0;
  for(int i=0;i<check.Bytes.Length;i+=4){if(result.Bytes[i+3]>0&&(check.Bytes[i]!=before[i]||check.Bytes[i+1]!=before[i+1]||check.Bytes[i+2]!=before[i+2]))color++;if(result.Bytes[i+3]==before[i+3]&&(check.Bytes[i]!=before[i]||check.Bytes[i+1]!=before[i+1]||check.Bytes[i+2]!=before[i+2]||check.Bytes[i+3]!=before[i+3]))unchanged++;if(check.Bytes[i+3]>=250&&check.Bytes[i]>=245&&check.Bytes[i+1]>=245&&check.Bytes[i+2]>=245)white++;}
  if(unchanged>0||color>0)throw new Exception("Pixel preservation check failed");
  return new PixelEditReport{Output=target,Width=result.Width,Height=result.Height,ClearedPixels=cleared,PreservedWhitePixels=white,UnchangedPixelMismatches=unchanged,ColorMismatches=color};
 }
}
