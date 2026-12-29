Last updated: 2026-12-07

# مكتبة python_osc للغة APL

مكتبة pythonosc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pythonosc`.

## التثبيت

```
عمار مكتبة تحميل python_osc
```

أو من داخل مشروعك:

```apl
استورد pythonosc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pythonosc`، فلازم تكون متسطبة:

```
pip install python-osc
```

## الكلمات اللي بتضيفها

**145 عنصراً عربياً** (الدوال: 120، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيثونوسك_بارسينج_سليب_بروتوكول_خطأ` | `pythonosc.parsing.slip.ProtocolError` | دالة |
| `بيثونوسك_بارسينج_سليب_ديكود` | `pythonosc.parsing.slip.decode` | دالة |
| `بيثونوسك_بارسينج_سليب_هل_فاليد` | `pythonosc.parsing.slip.is_valid` | دالة |
| `بيثونوسك_بارسينج_سليب_ينكود` | `pythonosc.parsing.slip.encode` | دالة |
| `بيثونوسك_بارسينج_فرامينج_SLIP_فرامينج` | `pythonosc.parsing.framing.SLIPFraming` | دالة |
| `بيثونوسك_بارسينج_فرامينج_SLIP_فرامينج_ديكود_تدفق` | `pythonosc.parsing.framing.SLIPFraming.decode_stream` | دالة |
| `بيثونوسك_بارسينج_فرامينج_SLIP_فرامينج_ينكود` | `pythonosc.parsing.framing.SLIPFraming.encode` | دالة |
| `بيثونوسك_بارسينج_فرامينج_بيناري_طول_فرامينج` | `pythonosc.parsing.framing.BinaryLengthFraming` | دالة |
| `بيثونوسك_بارسينج_فرامينج_بيناري_طول_فرامينج_ديكود_تدفق` | `pythonosc.parsing.framing.BinaryLengthFraming.decode_stream` | دالة |
| `بيثونوسك_بارسينج_فرامينج_بيناري_طول_فرامينج_ينكود` | `pythonosc.parsing.framing.BinaryLengthFraming.encode` | دالة |
| `بيثونوسك_بارسينج_فرامينج_فرامينج` | `pythonosc.parsing.framing.Framing` | دالة |
| `بيثونوسك_بارسينج_فرامينج_فرامينج_بارسير` | `pythonosc.parsing.framing.FramingParser` | دالة |
| `بيثونوسك_بارسينج_فرامينج_فرامينج_بارسير_ريسيت` | `pythonosc.parsing.framing.FramingParser.reset` | دالة |
| `بيثونوسك_بارسينج_فرامينج_فرامينج_بارسير_فيد` | `pythonosc.parsing.framing.FramingParser.feed` | دالة |
| `بيثونوسك_بارسينج_فرامينج_فرامينج_ديكود_تدفق` | `pythonosc.parsing.framing.Framing.decode_stream` | دالة |
| `بيثونوسك_بارسينج_فرامينج_فرامينج_ينكود` | `pythonosc.parsing.framing.Framing.encode` | دالة |
| `بيثونوسك_بارسينج_نتب_بارس_تيميستامب` | `pythonosc.parsing.ntp.parse_timestamp` | دالة |
| `بيثونوسك_بارسينج_نتب_تيميستامب` | `pythonosc.parsing.ntp.Timestamp` | دالة |
| `بيثونوسك_بارسينج_نتب_سيستيم_وقت_إلى_نتب` | `pythonosc.parsing.ntp.system_time_to_ntp` | دالة |
| `بيثونوسك_بارسينج_نتب_سيستيم_وقت_إلى_نتب_يبوتش` | `pythonosc.parsing.ntp.system_time_to_ntp_epoch` | دالة |
| `بيثونوسك_بارسينج_نتب_نتب_إلى_سيستيم_وقت` | `pythonosc.parsing.ntp.ntp_to_system_time` | دالة |
| `بيثونوسك_بارسينج_نتب_نتب_خطأ` | `pythonosc.parsing.ntp.NtpError` | دالة |
| `بيثونوسك_بارسينج_نتب_نتب_وقت_إلى_سيستيم_يبوتش` | `pythonosc.parsing.ntp.ntp_time_to_system_epoch` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_اكتب_بلوب` | `pythonosc.parsing.osc_types.write_blob` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_اكتب_تاريخ` | `pythonosc.parsing.osc_types.write_date` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_اكتب_داوبل` | `pythonosc.parsing.osc_types.write_double` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_اكتب_رجبا` | `pythonosc.parsing.osc_types.write_rgba` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_اكتب_صحيح` | `pythonosc.parsing.osc_types.write_int` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_اكتب_صحيح_64` | `pythonosc.parsing.osc_types.write_int64` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_اكتب_عشري` | `pythonosc.parsing.osc_types.write_float` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_اكتب_ميدي` | `pythonosc.parsing.osc_types.write_midi` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_اكتب_نص` | `pythonosc.parsing.osc_types.write_string` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_بارس_خطأ` | `pythonosc.parsing.osc_types.ParseError` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_بويلد_خطأ` | `pythonosc.parsing.osc_types.BuildError` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_بلوب` | `pythonosc.parsing.osc_types.get_blob` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_تاريخ` | `pythonosc.parsing.osc_types.get_date` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_تيميتاج` | `pythonosc.parsing.osc_types.get_timetag` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_داوبل` | `pythonosc.parsing.osc_types.get_double` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_رجبا` | `pythonosc.parsing.osc_types.get_rgba` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_صحيح` | `pythonosc.parsing.osc_types.get_int` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_صحيح_64` | `pythonosc.parsing.osc_types.get_int64` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_عشري` | `pythonosc.parsing.osc_types.get_float` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_ميدي` | `pythonosc.parsing.osc_types.get_midi` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_نص` | `pythonosc.parsing.osc_types.get_string` | دالة |
| `بيثونوسك_بارسينج_وسك_أنواع_جلب_وينت_64` | `pythonosc.parsing.osc_types.get_uint64` | دالة |
| `بيثونوسك_تكب_كلينت_TCP_ديسباتش_كلينت` | `pythonosc.tcp_client.TCPDispatchClient` | دالة |
| `بيثونوسك_تكب_كلينت_TCP_ديسباتش_كلينت_هاندل_ميساجيس` | `pythonosc.tcp_client.TCPDispatchClient.handle_messages` | دالة |
| `بيثونوسك_تكب_كلينت_TCP_كلينت` | `pythonosc.tcp_client.TCPClient` | دالة |
| `بيثونوسك_تكب_كلينت_TCP_كلينت_أغلق` | `pythonosc.tcp_client.TCPClient.close` | دالة |
| `بيثونوسك_تكب_كلينت_TCP_كلينت_ريسيف` | `pythonosc.tcp_client.TCPClient.receive` | دالة |
| `بيثونوسك_تكب_كلينت_TCP_كلينت_سيند` | `pythonosc.tcp_client.TCPClient.send` | دالة |
| `بيثونوسك_تكب_كلينت_اسينك_TCP_كلينت` | `pythonosc.tcp_client.AsyncTCPClient` | دالة |
| `بيثونوسك_تكب_كلينت_اسينك_TCP_كلينت_أغلق` | `pythonosc.tcp_client.AsyncTCPClient.close` | دالة |
| `بيثونوسك_تكب_كلينت_اسينك_TCP_كلينت_ريسيف` | `pythonosc.tcp_client.AsyncTCPClient.receive` | دالة |
| `بيثونوسك_تكب_كلينت_اسينك_TCP_كلينت_سيند` | `pythonosc.tcp_client.AsyncTCPClient.send` | دالة |
| `بيثونوسك_تكب_كلينت_اسينك_ديسباتش_TCP_كلينت` | `pythonosc.tcp_client.AsyncDispatchTCPClient` | دالة |
| `بيثونوسك_تكب_كلينت_اسينك_ديسباتش_TCP_كلينت_هاندل_ميساجيس` | `pythonosc.tcp_client.AsyncDispatchTCPClient.handle_messages` | دالة |
| `بيثونوسك_تكب_كلينت_اسينك_سيمبل_TCP_كلينت` | `pythonosc.tcp_client.AsyncSimpleTCPClient` | دالة |
| `بيثونوسك_تكب_كلينت_اسينك_سيمبل_TCP_كلينت_جلب_ميساجيس` | `pythonosc.tcp_client.AsyncSimpleTCPClient.get_messages` | دالة |
| `بيثونوسك_تكب_كلينت_اسينك_سيمبل_TCP_كلينت_سيند_ميساج` | `pythonosc.tcp_client.AsyncSimpleTCPClient.send_message` | دالة |
| `بيثونوسك_تكب_كلينت_سيمبل_TCP_كلينت` | `pythonosc.tcp_client.SimpleTCPClient` | دالة |
| `بيثونوسك_تكب_كلينت_سيمبل_TCP_كلينت_جلب_ميساجيس` | `pythonosc.tcp_client.SimpleTCPClient.get_messages` | دالة |
| `بيثونوسك_تكب_كلينت_سيمبل_TCP_كلينت_سيند_ميساج` | `pythonosc.tcp_client.SimpleTCPClient.send_message` | دالة |
| `بيثونوسك_ديسباتشير_ديسباتشير` | `pythonosc.dispatcher.Dispatcher` | دالة |
| `بيثونوسك_ديسباتشير_ديسباتشير_استدعاء_هاندليرس_فور_باكيت` | `pythonosc.dispatcher.Dispatcher.call_handlers_for_packet` | دالة |
| `بيثونوسك_ديسباتشير_ديسباتشير_اسينك_استدعاء_هاندليرس_فور_باكيت` | `pythonosc.dispatcher.Dispatcher.async_call_handlers_for_packet` | دالة |
| `بيثونوسك_ديسباتشير_ديسباتشير_ضبط_افتراضي_هاندلير` | `pythonosc.dispatcher.Dispatcher.set_default_handler` | دالة |
| `بيثونوسك_ديسباتشير_ديسباتشير_طبّق` | `pythonosc.dispatcher.Dispatcher.map` | دالة |
| `بيثونوسك_ديسباتشير_ديسباتشير_هاندليرس_فور_ادريس` | `pythonosc.dispatcher.Dispatcher.handlers_for_address` | دالة |
| `بيثونوسك_ديسباتشير_ديسباتشير_ونماب` | `pythonosc.dispatcher.Dispatcher.unmap` | دالة |
| `بيثونوسك_ديسباتشير_هاندلير` | `pythonosc.dispatcher.Handler` | دالة |
| `بيثونوسك_ديسباتشير_هاندلير_اسينك_ينفوك` | `pythonosc.dispatcher.Handler.async_invoke` | دالة |
| `بيثونوسك_ديسباتشير_هاندلير_ينفوك` | `pythonosc.dispatcher.Handler.invoke` | دالة |
| `بيثونوسك_ودب_كلينت_UDP_كلينت` | `pythonosc.udp_client.UDPClient` | دالة |
| `بيثونوسك_ودب_كلينت_UDP_كلينت_أغلق` | `pythonosc.udp_client.UDPClient.close` | دالة |
| `بيثونوسك_ودب_كلينت_UDP_كلينت_ريسيف` | `pythonosc.udp_client.UDPClient.receive` | دالة |
| `بيثونوسك_ودب_كلينت_UDP_كلينت_سيند` | `pythonosc.udp_client.UDPClient.send` | دالة |
| `بيثونوسك_ودب_كلينت_ديسباتش_كلينت` | `pythonosc.udp_client.DispatchClient` | دالة |
| `بيثونوسك_ودب_كلينت_ديسباتش_كلينت_هاندل_ميساجيس` | `pythonosc.udp_client.DispatchClient.handle_messages` | دالة |
| `بيثونوسك_ودب_كلينت_سيمبل_UDP_كلينت` | `pythonosc.udp_client.SimpleUDPClient` | دالة |
| `بيثونوسك_ودب_كلينت_سيمبل_UDP_كلينت_جلب_ميساجيس` | `pythonosc.udp_client.SimpleUDPClient.get_messages` | دالة |
| `بيثونوسك_ودب_كلينت_سيمبل_UDP_كلينت_سيند_ميساج` | `pythonosc.udp_client.SimpleUDPClient.send_message` | دالة |
| `بيثونوسك_وسك_باكيت_بارس_خطأ` | `pythonosc.osc_packet.ParseError` | دالة |
| `بيثونوسك_وسك_باكيت_تيميد_ميساج` | `pythonosc.osc_packet.TimedMessage` | دالة |
| `بيثونوسك_وسك_باكيت_وسك_باكيت` | `pythonosc.osc_packet.OscPacket` | دالة |
| `بيثونوسك_وسك_بوندل_بارس_خطأ` | `pythonosc.osc_bundle.ParseError` | دالة |
| `بيثونوسك_وسك_بوندل_بويلدير_بويلد_خطأ` | `pythonosc.osc_bundle_builder.BuildError` | دالة |
| `بيثونوسك_وسك_بوندل_بويلدير_وسك_بوندل_بويلدير` | `pythonosc.osc_bundle_builder.OscBundleBuilder` | دالة |
| `بيثونوسك_وسك_بوندل_بويلدير_وسك_بوندل_بويلدير_أضف_كونتينت` | `pythonosc.osc_bundle_builder.OscBundleBuilder.add_content` | دالة |
| `بيثونوسك_وسك_بوندل_بويلدير_وسك_بوندل_بويلدير_بويلد` | `pythonosc.osc_bundle_builder.OscBundleBuilder.build` | دالة |
| `بيثونوسك_وسك_بوندل_وسك_بوندل` | `pythonosc.osc_bundle.OscBundle` | دالة |
| `بيثونوسك_وسك_بوندل_وسك_بوندل_دجرام_هل_بوندل` | `pythonosc.osc_bundle.OscBundle.dgram_is_bundle` | دالة |
| `بيثونوسك_وسك_بوندل_وسك_بوندل_كونتينت` | `pythonosc.osc_bundle.OscBundle.content` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_TCP_هاندلير` | `pythonosc.osc_tcp_server.TCPHandler` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_TCP_هاندلير_هاندل` | `pythonosc.osc_tcp_server.TCPHandler.handle` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_اسينك_وسكتكب_سيرفير` | `pythonosc.osc_tcp_server.AsyncOSCTCPServer` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_اسينك_وسكتكب_سيرفير_إيقاف` | `pythonosc.osc_tcp_server.AsyncOSCTCPServer.stop` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_اسينك_وسكتكب_سيرفير_بدء` | `pythonosc.osc_tcp_server.AsyncOSCTCPServer.start` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_اسينك_وسكتكب_سيرفير_هاندل` | `pythonosc.osc_tcp_server.AsyncOSCTCPServer.handle` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_بلوكينج_وسكتكب_سيرفير` | `pythonosc.osc_tcp_server.BlockingOSCTCPServer` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_ثريدينج_وسكتكب_سيرفير` | `pythonosc.osc_tcp_server.ThreadingOSCTCPServer` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_جلب_فرامينج` | `pythonosc.osc_tcp_server.get_framing` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_فوركينج_وسكتكب_سيرفير` | `pythonosc.osc_tcp_server.ForkingOSCTCPServer` | دالة |
| `بيثونوسك_وسك_تكب_سيرفير_وسكتكب_سيرفير` | `pythonosc.osc_tcp_server.OSCTCPServer` | دالة |
| `بيثونوسك_وسك_سيرفير_اسينك_يوسكودب_سيرفير` | `pythonosc.osc_server.AsyncIOOSCUDPServer` | دالة |
| `بيثونوسك_وسك_سيرفير_اسينك_يوسكودب_سيرفير_إنشاء_سيرف_يندبوينت` | `pythonosc.osc_server.AsyncIOOSCUDPServer.create_serve_endpoint` | دالة |
| `بيثونوسك_وسك_سيرفير_اسينك_يوسكودب_سيرفير_سيرف` | `pythonosc.osc_server.AsyncIOOSCUDPServer.serve` | دالة |
| `بيثونوسك_وسك_سيرفير_بلوكينج_وسكودب_سيرفير` | `pythonosc.osc_server.BlockingOSCUDPServer` | دالة |
| `بيثونوسك_وسك_سيرفير_ثريدينج_وسكودب_سيرفير` | `pythonosc.osc_server.ThreadingOSCUDPServer` | دالة |
| `بيثونوسك_وسك_سيرفير_فوركينج_وسكودب_سيرفير` | `pythonosc.osc_server.ForkingOSCUDPServer` | دالة |
| `بيثونوسك_وسك_سيرفير_وسكودب_سيرفير` | `pythonosc.osc_server.OSCUDPServer` | دالة |
| `بيثونوسك_وسك_سيرفير_وسكودب_سيرفير_فيريفي_ريكويست` | `pythonosc.osc_server.OSCUDPServer.verify_request` | دالة |
| `بيثونوسك_وسك_ميساج_بارس_خطأ` | `pythonosc.osc_message.ParseError` | دالة |
| `بيثونوسك_وسك_ميساج_بويلدير_بويلد_خطأ` | `pythonosc.osc_message_builder.BuildError` | دالة |
| `بيثونوسك_وسك_ميساج_بويلدير_بويلد_مسج` | `pythonosc.osc_message_builder.build_msg` | دالة |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير` | `pythonosc.osc_message_builder.OscMessageBuilder` | دالة |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_أضف_ارج` | `pythonosc.osc_message_builder.OscMessageBuilder.add_arg` | دالة |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_بويلد` | `pythonosc.osc_message_builder.OscMessageBuilder.build` | دالة |
| `بيثونوسك_وسك_ميساج_وسك_ميساج` | `pythonosc.osc_message.OscMessage` | دالة |
| `بيثونوسك_وسك_ميساج_وسك_ميساج_دجرام_هل_ميساج` | `pythonosc.osc_message.OscMessage.dgram_is_message` | دالة |
| `بيثونوسك_بارسينج_سليب_END` | `pythonosc.parsing.slip.END` | ثابت |
| `بيثونوسك_بارسينج_سليب_END_END` | `pythonosc.parsing.slip.END_END` | ثابت |
| `بيثونوسك_بارسينج_سليب_ESC` | `pythonosc.parsing.slip.ESC` | ثابت |
| `بيثونوسك_بارسينج_سليب_ESC_END` | `pythonosc.parsing.slip.ESC_END` | ثابت |
| `بيثونوسك_بارسينج_سليب_ESC_ESC` | `pythonosc.parsing.slip.ESC_ESC` | ثابت |
| `بيثونوسك_بارسينج_فرامينج_END` | `pythonosc.parsing.framing.END` | ثابت |
| `بيثونوسك_بارسينج_نتب_يميدياتيلي` | `pythonosc.parsing.ntp.IMMEDIATELY` | ثابت |
| `بيثونوسك_بارسينج_وسك_أنواع_يميدياتيلي` | `pythonosc.parsing.osc_types.IMMEDIATELY` | ثابت |
| `بيثونوسك_تكب_كلينت_MODE_1_1` | `pythonosc.tcp_client.MODE_1_1` | ثابت |
| `بيثونوسك_وسك_بوندل_بويلدير_يميدياتيلي` | `pythonosc.osc_bundle_builder.IMMEDIATELY` | ثابت |
| `بيثونوسك_وسك_تكب_سيرفير_MODE_1_0` | `pythonosc.osc_tcp_server.MODE_1_0` | ثابت |
| `بيثونوسك_وسك_تكب_سيرفير_MODE_1_1` | `pythonosc.osc_tcp_server.MODE_1_1` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_ARRAY_START` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_ARRAY_START` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_ARRAY_STOP` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_ARRAY_STOP` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_BLOB` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_BLOB` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_FALSE` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_FALSE` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_FLOAT` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_FLOAT` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_INT` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_INT` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_INT64` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_INT64` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_MIDI` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_MIDI` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_NIL` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_NIL` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_RGBA` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_RGBA` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_TRUE` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_TRUE` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_داوبل` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_DOUBLE` | ثابت |
| `بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_نص` | `pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_STRING` | ثابت |
