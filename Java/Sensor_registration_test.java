package application;


import java.util.concurrent.TimeUnit;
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

import javax.inject.Inject;
import com.kuka.roboticsAPI.applicationModel.RoboticsAPIApplication;
import static com.kuka.roboticsAPI.motionModel.BasicMotions.*;

import com.kuka.roboticsAPI.deviceModel.LBR;
import com.kuka.roboticsAPI.geometricModel.Frame;
import com.kuka.roboticsAPI.sensorModel.DataRecorder;
import com.kuka.roboticsAPI.sensorModel.DataRecorder.AngleUnit;
import com.kuka.roboticsAPI.uiModel.ApplicationDialogType;


public class Sensor_registration_Test extends RoboticsAPIApplication {
    @Inject
    private LBR iiwa7; 
    //Socket Program
    private DatagramSocket socket;
	private int port = 30000; 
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
	

    private final static String informationText=
            "Press 'OK' to proceed!"+ "\n" +
                    "\n" +
                    "The robot moves as per the given program " +
                    "given path will be executed." + "\n" +
                    "In a next step the robot will move in nullspace by ? in both directions.";



        @Override
        public void initialize() {
            // initialize your application here
            // Socket program
            		try {
			socket = new DatagramSocket(port);
		} catch (IOException e) {
			e.printStackTrace();
			System.exit(1);
		}
            //Arm angle 
            iiwa7 = getContext().getDeviceFromType(LBR.class);
        }

        @Override
        public void dispose() {
        if (socket.isConnected()){
			socket.close();
		}
        }

		@Override
		public void run() {

			// Logger function
			//getLogger().info("Show modal dialog and wait for user to confirm");
			//int isCancel = getApplicationUI().displayModalDialog(ApplicationDialogType.QUESTION, informationText, "OK", "Cancel");
			//if (isCancel == 1)
			//{
			//        return;
			//}

			// Log or recording

			DataRecorder rec = new DataRecorder("Recording_Joint_Limit.log",600,TimeUnit.SECONDS,10);


			rec.addCurrentJointPosition(iiwa7, AngleUnit.Degree);

			//rec.addCurrentCartesianPositionXYZ(current);
			
			double override = 0.5;
			getApplicationControl().setApplicationOverride(override);
			iiwa7.move(ptpHome());

			System.out.println("Point1  "\n");
			iiwa7.move(ptp(-0.5675810727,1.570796327,0,0,-1.570796327,-0.5675810727,1.570796327));
			Frame P1 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point2 \n");
			iiwa7.move(ptp(-0.5675810727,1.164832743,0,0,-2.125461963,-0.6846926656,2.245366083));
			Frame P2 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point3 \n");
			iiwa7.move(ptp(0.5675810727,1.164483677,0,0,2.125461963,-0.6846926656,-2.245366083));
			Frame P3 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point4 \n");
			iiwa7.move(ptp(0.5675810727,1.570796327,0,0,1.570796327,-0.5675810727,-1.570796327));
			Frame P4 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point5 \n");
			iiwa7.move(ptp(-0.5675810727,1.570796327,0,0,-1.570796327,-0.5675810727,1.570796327));
			Frame P5 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point6 \n");
			iiwa7.move(ptp(0.5675810727,1.570796327,0,0,1.570796327,-0.5675810727,-1.570796327));
			Frame P6 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point7 \n");
			iiwa7.move(ptp(0.8016297254,1.054877,0,-1.031768841,1.125213769,-0.9210102463,-0.9025097562));
			Frame P7 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point8 \n");
			iiwa7.move(ptp(0.8016297254,1.04894288,0,0,2.020218609,-0.9234537072,-2.245366083));
			Frame P8 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point9 \n");
			iiwa7.move(ptp(-0.8016297254,1.04894288,0,0,-2.020218609,-0.9234537072,2.245366083));
			Frame P9 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point10 \n");
			iiwa7.move(ptp(-0.8016297254,1.054877,0,-1.031664121,-1.125213769,-0.9210102463,0.9025097562));
			Frame P10 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
			System.out.println("Point11 \n");
			iiwa7.move(ptp(0,0.3216641811,0,-1.714087858,0,-0.4651302457,0));
			Frame P11 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
			try {
				Thread.sleep(25);
			} catch (InterruptedException e) {
				// TODO Automatisch generierter Erfassungsblock
				e.printStackTrace();
			}
			iiwa7.move(ptpHome());
		   
		  //Logger Function
            //getLogger().info("Show modal dialog and wait for user to confirm");
            //int isCancel = getApplicationUI().displayModalDialog(ApplicationDialogType.QUESTION, informationText, "OK", "Cancel");
            //if (isCancel == 1)
            //{
            //    return;
            //}
           
            // socket program
		
		
		System.out.println("Start"); 
		System.out.println("udpClient" ); 
		String message = "b";
		
		try {
			socket.setReuseAddress(true);
		} catch (SocketException e) {e.printStackTrace();}
		
		sendMessage(message);
		System.out.println("sent: " + message + " from port: " + socket.getLocalPort() );

		sendMessage(message);
		System.out.println("sent: " + message + " from port: " + socket.getLocalPort() );
		
		socket.close();
		System.out.println(socket.isConnected());
		
		getLogger().info("Show modal dialog and wait for user to confirm");
        int isCancel = getApplicationUI().displayModalDialog(ApplicationDialogType.QUESTION, informationText, "OK", "Cancel");
        if (isCancel == 1)
        {
            return;
        }
			
			
		rec.enable();

			rec.startRecording();

			iiwa7.move(ptpHome());


			iiwa7.move(ptp(P1));
			iiwa7.move(ptp(P2));

			iiwa7.move(ptp(P3));
			iiwa7.move(ptp(P4));

			iiwa7.move(ptp(P5));
			iiwa7.move(ptp(P6));

			iiwa7.move(ptp(P7));
			iiwa7.move(ptp(P8));

			iiwa7.move(ptp(P9));
			iiwa7.move(ptp(P10));

			iiwa7.move(ptp(P11));
			iiwa7.move(ptp(P12));

		  
			iiwa7.move(ptpHome());

			rec.stopRecording();
		}

	}



