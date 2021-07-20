package application;

import java.io.*;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.SocketException;
import java.net.UnknownHostException;  
import javax.inject.Inject;
import com.kuka.roboticsAPI.applicationModel.RoboticsAPIApplication;
import static com.kuka.roboticsAPI.motionModel.BasicMotions.*;
import com.kuka.roboticsAPI.deviceModel.LBR;



/**
 * Implementation of a robot application.
 * <p>
 * The application provides a {@link RoboticsAPITask#initialize()} and a 
 * {@link RoboticsAPITask#run()} method, which will be called successively in 
 * the application lifecycle. The application will terminate automatically after 
 * the {@link RoboticsAPITask#run()} method has finished or after stopping the 
 * task. The {@link RoboticsAPITask#dispose()} method will be called, even if an 
 * exception is thrown during initialization or run. 
 * <p>
 * <b>It is imperative to call <code>super.dispose()</code> when overriding the 
 * {@link RoboticsAPITask#dispose()} method.</b> 
 * 
 * @see UseRoboticsAPIContext
 * @see #initialize()
 * @see #run()
 * @see #dispose()
 */




public class udp_sample extends RoboticsAPIApplication {
	@Inject
	private LBR lBR_iiwa_7_R800_1;
	private DatagramSocket socket;
	private int port = 30000; //30000 before
	private String IP_laptop = "10.1.1.168";
	
	public void sendMessage(String msg, InetAddress address, int port){
			try {  
				byte[] bufferO = new byte[1024];
				bufferO = msg.getBytes();    
				DatagramPacket packet = new DatagramPacket(bufferO, bufferO.length,address, port);
				DatagramSocket socket = new DatagramSocket(); 
				socket.send(packet); 
				System.out.println(socket.isConnected());
				socket.close();
				System.out.println(socket.isConnected());
			} catch (UnknownHostException e) { e.printStackTrace(); } 
			  catch (IOException e) 		 { e.printStackTrace();  }  
	}
	
	public void sendMessage(String msg){
		try {  
			byte[] bufferO = new byte[1024];
			bufferO = msg.getBytes();    
			DatagramPacket packet = new DatagramPacket(bufferO, bufferO.length, InetAddress.getByName(IP_laptop), port);
			socket.send(packet); 
		} catch (UnknownHostException e) { e.printStackTrace(); } 
		  catch (IOException e) 		 { e.printStackTrace();  }  
}
	

	@Override
	public void initialize() {
		// initialize your application here
		try {
			socket = new DatagramSocket(port);
		} catch (IOException e) {
			e.printStackTrace();
			System.exit(1);
		}		
	}
		      	
	@Override
	public void run() {
		// your application execution starts here
		
		lBR_iiwa_7_R800_1.move(ptpHome());
		
		System.out.println("Start"); 
		System.out.println("udpClient" ); 
		String message = "Hello";
		String message1 = "b";
		//String message2 = "e";
		
		/*
		
		try {
				sendMessage(message,InetAddress.getByName("10.1.1.168"),30000);
				System.out.println("sent: " + message + " 1 to client: " + "10.1.1.168" );
			} catch (UnknownHostException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}  
		
		try {
			sendMessage(message,InetAddress.getByName("10.1.1.168"),30011);
			System.out.println("sent: " + message + " 2 to client: " + "10.1.1.168" );
		} catch (UnknownHostException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
		*/
		
		try {
			socket.setReuseAddress(true);
		} catch (SocketException e) {e.printStackTrace();}
		
		sendMessage(message);
		System.out.println("sent: " + message + " from port: " + socket.getLocalPort() );

		sendMessage(message);
		System.out.println("sent: " + message + " from port: " + socket.getLocalPort() );
		
		//For start trigger to motive software
		sendMessage(message1);
		System.out.println("sent: " + message1 + " from port: " + socket.getLocalPort() );

		
		
		//For stop trigger to motive software
//		sendMessage(message2);
//		System.out.println("sent: " + message2 + " from port: " + socket.getLocalPort() );
//

	
		socket.close();
		System.out.println(socket.isConnected());

	}
	
	public void dispose(){
		if (socket.isConnected()){
			socket.close();
		}
	}
}

