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


public class Joint_Limit_Test extends RoboticsAPIApplication {
    @Inject
    private LBR iiwa7; //joint_limit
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
            "Press 'Ok' to proceed!"+ "\n" +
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

			DataRecorder rec = new DataRecorder("Recording_Joint_Limit_1.log",600,TimeUnit.SECONDS,10);


			rec.addCurrentJointPosition(iiwa7, AngleUnit.Degree);

			//rec.addCurrentCartesianPositionXYZ(current);
			
			double override = 0.3;
			getApplicationControl().setApplicationOverride(override);
			iiwa7.move(ptpHome());

			System.out.println("Point1  \n");
			iiwa7.move(ptp(0.1715658655,0.5742133239,0,-1.745329252,0.2469640892,-0.7731808586,-0.1785471825));
			Frame P1 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point2 \n");
			iiwa7.move(ptp(0.398982267,0.6134832321,0,-1.658062789,0.5682792044,-0.7777187147,-0.3516838443));
			Frame P2 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point3 \n");
			iiwa7.move(ptp(0.1715658655,0.5742133239,0.0,-2.068040631,0.2469640892,-0.7731808586,-0.1785471825));
			Frame P3 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point4 \n");
			iiwa7.move(ptp(0.398982267,0.6134832321,0.0,-1.984613892,0.5682792044,-0.7777187147,-0.3516838443));
			Frame P4 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point5 \n");
			iiwa7.move(ptp(-1.38003184,0.4420918995,0,1.676912345,1.709899068,1.832595715,1.746550982));
			Frame P5 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point6 \n");
			iiwa7.move(ptp(-1.435184244,0.205425253,0,1.518785515,1.762838395,1.745329252,1.822647338));
			Frame P6 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point7 \n");
			iiwa7.move(ptp(-1.38003184,0.4420918995,0.0,1.676912345,1.709899068,2.080257935,1.746550982));
			Frame P7 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point8 \n");
			iiwa7.move(ptp(-1.435184244,0.205425253,0.0,1.518785515,1.762838395,2.008524903,1.822647338));
			Frame P8 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point9 \n");
			iiwa7.move(ptp(2.33811811512944, 1.5382843334887462, 1.3003051993208152, 1.533048345732763, 2.871488989209655, 1.4085697181512757, -0.13203415791337103));
			Frame P9 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point10 \n");
			iiwa7.move(ptp(1.9666579450982347, 1.3747242932966015, 1.49219367860208, 1.4179107203079493, 2.6998672732025484, 1.1953044461915845, 0.10062172203597708));
			Frame P10 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point11 \n");
			iiwa7.move(ptp(1.5421310391601417, 2.0824814849190822, -0.13161876955139637, 1.738052974342765, -1.4707557993998335, 1.8496824879710705, 0.5400327958350775));
			Frame P11 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point12 \n");
			iiwa7.move(ptp(1.2472122834751478, 2.06542263681009, 0.0, 1.659633585721408, -1.174257520741785, 1.6009905228543984, 0.5565854984609917));
			Frame P12 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point13 \n");
			iiwa7.move(ptp(2.2922246824482486, 1.401984590883501, 0.29661870637643634, 1.9981716100722442, -2.430981848640302, 1.4212251005574865, -1.2054535357919318));
			Frame P13 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point14 \n");
			iiwa7.move(ptp(1.8577633624078043, 1.3917517254790583, 0.3338203993826954, 1.9871847624309396, -2.0513552830390154, 1.4965901629878535, -1.433116028751324));
			Frame P14 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point15 \n");
			iiwa7.move(ptp(-1.3800318395519162, 0.4422664324553631, 0.0, 2.083224995180432, 1.7098990681788446, 2.080257935452041, 1.7465509824707255));
			Frame P15 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point16 \n");
			iiwa7.move(ptp(-1.8195057452040886, 0.43371431912059094, 0.0, 2.0783380732748475, 1.6634733100757955, 1.6444492212290571, 1.6976817634148842));
			Frame P16 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point17 \n");
			iiwa7.move(ptp(1.466851497863122, 0.2973691979547939, -2.911366271959221, 1.9823746350124434, 1.3405315479207807, 1.3289774682725783, -0.7387315498576239));
			Frame P17 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point18 \n");
			iiwa7.move(ptp(1.2323019356753604, 0.30195068724127894, -2.9147173041230507, 1.9759064448045522, 1.1734494332981114, 1.1509783191786847, -0.6973550292805943));
			Frame P18 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point19 \n");
			iiwa7.move(ptp(1.6489870772842425, 2.088460982936415, 0.0, 1.7379988691359531, -1.5524703696489561, 2.085842989058423, 0.5338962181850654));
			Frame P19= iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point20 \n");
			iiwa7.move(ptp(1.4430382255489118, 2.086366587834022, 0.0, 1.7303543270122181, -1.3606586848547793, 2.014459022651855, 0.5307546255314756));
			Frame P20 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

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
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P2));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

			iiwa7.move(ptp(P3));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P4));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

			iiwa7.move(ptp(P5));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P6));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

			iiwa7.move(ptp(P7));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P8));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

			iiwa7.move(ptp(P9));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P10));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

			iiwa7.move(ptp(P11));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P12));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

			iiwa7.move(ptp(P13));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P14));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

			iiwa7.move(ptp(P15));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P16));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

			iiwa7.move(ptp(P17));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P18));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

			iiwa7.move(ptp(P19));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
			iiwa7.move(lin(P20));
			try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

		  
			iiwa7.move(ptpHome());

			rec.stopRecording();
		}

	}



