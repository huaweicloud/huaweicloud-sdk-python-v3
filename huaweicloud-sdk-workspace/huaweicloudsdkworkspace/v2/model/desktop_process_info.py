# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DesktopProcessInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'pid': 'int',
        'name': 'str',
        'status': 'str',
        'commandline': 'str',
        'session_id': 'int',
        'cpu_percent': 'float',
        'arch': 'str',
        'group_id': 'int',
        'group_name': 'str',
        'huawei_cloud_process': 'int',
        'memory': 'DesktopProcessMemoryInfo',
        'disk': 'DesktopProcessDiskInfo',
        'network': 'DesktopProcessNetworkInfo',
        'gpu': 'DesktopProcessGpuInfo',
        'thread_count': 'int',
        'handle_count': 'int',
        'user': 'str',
        'start_time': 'int'
    }

    attribute_map = {
        'pid': 'pid',
        'name': 'name',
        'status': 'status',
        'commandline': 'commandline',
        'session_id': 'session_id',
        'cpu_percent': 'cpu_percent',
        'arch': 'arch',
        'group_id': 'group_id',
        'group_name': 'group_name',
        'huawei_cloud_process': 'huawei_cloud_process',
        'memory': 'memory',
        'disk': 'disk',
        'network': 'network',
        'gpu': 'gpu',
        'thread_count': 'thread_count',
        'handle_count': 'handle_count',
        'user': 'user',
        'start_time': 'start_time'
    }

    def __init__(self, pid=None, name=None, status=None, commandline=None, session_id=None, cpu_percent=None, arch=None, group_id=None, group_name=None, huawei_cloud_process=None, memory=None, disk=None, network=None, gpu=None, thread_count=None, handle_count=None, user=None, start_time=None):
        r"""DesktopProcessInfo

        The model defined in huaweicloud sdk

        :param pid: 进程ID。
        :type pid: int
        :param name: 进程名称。
        :type name: str
        :param status: 进程状态。running 运行中，stopped 已停止。
        :type status: str
        :param commandline: 进程命令行。
        :type commandline: str
        :param session_id: 会话ID。
        :type session_id: int
        :param cpu_percent: CPU占用率。
        :type cpu_percent: float
        :param arch: 进程架构。
        :type arch: str
        :param group_id: 进程组ID。
        :type group_id: int
        :param group_name: 进程组名称。
        :type group_name: str
        :param huawei_cloud_process: 是否为云桌面关键进程，1表示是，0表示否。
        :type huawei_cloud_process: int
        :param memory: 
        :type memory: :class:`huaweicloudsdkworkspace.v2.DesktopProcessMemoryInfo`
        :param disk: 
        :type disk: :class:`huaweicloudsdkworkspace.v2.DesktopProcessDiskInfo`
        :param network: 
        :type network: :class:`huaweicloudsdkworkspace.v2.DesktopProcessNetworkInfo`
        :param gpu: 
        :type gpu: :class:`huaweicloudsdkworkspace.v2.DesktopProcessGpuInfo`
        :param thread_count: 线程数。
        :type thread_count: int
        :param handle_count: 句柄数。
        :type handle_count: int
        :param user: 进程所属用户。
        :type user: str
        :param start_time: 进程启动时间，Unix时间戳，单位秒。
        :type start_time: int
        """
        
        

        self._pid = None
        self._name = None
        self._status = None
        self._commandline = None
        self._session_id = None
        self._cpu_percent = None
        self._arch = None
        self._group_id = None
        self._group_name = None
        self._huawei_cloud_process = None
        self._memory = None
        self._disk = None
        self._network = None
        self._gpu = None
        self._thread_count = None
        self._handle_count = None
        self._user = None
        self._start_time = None
        self.discriminator = None

        if pid is not None:
            self.pid = pid
        if name is not None:
            self.name = name
        if status is not None:
            self.status = status
        if commandline is not None:
            self.commandline = commandline
        if session_id is not None:
            self.session_id = session_id
        if cpu_percent is not None:
            self.cpu_percent = cpu_percent
        if arch is not None:
            self.arch = arch
        if group_id is not None:
            self.group_id = group_id
        if group_name is not None:
            self.group_name = group_name
        if huawei_cloud_process is not None:
            self.huawei_cloud_process = huawei_cloud_process
        if memory is not None:
            self.memory = memory
        if disk is not None:
            self.disk = disk
        if network is not None:
            self.network = network
        if gpu is not None:
            self.gpu = gpu
        if thread_count is not None:
            self.thread_count = thread_count
        if handle_count is not None:
            self.handle_count = handle_count
        if user is not None:
            self.user = user
        if start_time is not None:
            self.start_time = start_time

    @property
    def pid(self):
        r"""Gets the pid of this DesktopProcessInfo.

        进程ID。

        :return: The pid of this DesktopProcessInfo.
        :rtype: int
        """
        return self._pid

    @pid.setter
    def pid(self, pid):
        r"""Sets the pid of this DesktopProcessInfo.

        进程ID。

        :param pid: The pid of this DesktopProcessInfo.
        :type pid: int
        """
        self._pid = pid

    @property
    def name(self):
        r"""Gets the name of this DesktopProcessInfo.

        进程名称。

        :return: The name of this DesktopProcessInfo.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this DesktopProcessInfo.

        进程名称。

        :param name: The name of this DesktopProcessInfo.
        :type name: str
        """
        self._name = name

    @property
    def status(self):
        r"""Gets the status of this DesktopProcessInfo.

        进程状态。running 运行中，stopped 已停止。

        :return: The status of this DesktopProcessInfo.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this DesktopProcessInfo.

        进程状态。running 运行中，stopped 已停止。

        :param status: The status of this DesktopProcessInfo.
        :type status: str
        """
        self._status = status

    @property
    def commandline(self):
        r"""Gets the commandline of this DesktopProcessInfo.

        进程命令行。

        :return: The commandline of this DesktopProcessInfo.
        :rtype: str
        """
        return self._commandline

    @commandline.setter
    def commandline(self, commandline):
        r"""Sets the commandline of this DesktopProcessInfo.

        进程命令行。

        :param commandline: The commandline of this DesktopProcessInfo.
        :type commandline: str
        """
        self._commandline = commandline

    @property
    def session_id(self):
        r"""Gets the session_id of this DesktopProcessInfo.

        会话ID。

        :return: The session_id of this DesktopProcessInfo.
        :rtype: int
        """
        return self._session_id

    @session_id.setter
    def session_id(self, session_id):
        r"""Sets the session_id of this DesktopProcessInfo.

        会话ID。

        :param session_id: The session_id of this DesktopProcessInfo.
        :type session_id: int
        """
        self._session_id = session_id

    @property
    def cpu_percent(self):
        r"""Gets the cpu_percent of this DesktopProcessInfo.

        CPU占用率。

        :return: The cpu_percent of this DesktopProcessInfo.
        :rtype: float
        """
        return self._cpu_percent

    @cpu_percent.setter
    def cpu_percent(self, cpu_percent):
        r"""Sets the cpu_percent of this DesktopProcessInfo.

        CPU占用率。

        :param cpu_percent: The cpu_percent of this DesktopProcessInfo.
        :type cpu_percent: float
        """
        self._cpu_percent = cpu_percent

    @property
    def arch(self):
        r"""Gets the arch of this DesktopProcessInfo.

        进程架构。

        :return: The arch of this DesktopProcessInfo.
        :rtype: str
        """
        return self._arch

    @arch.setter
    def arch(self, arch):
        r"""Sets the arch of this DesktopProcessInfo.

        进程架构。

        :param arch: The arch of this DesktopProcessInfo.
        :type arch: str
        """
        self._arch = arch

    @property
    def group_id(self):
        r"""Gets the group_id of this DesktopProcessInfo.

        进程组ID。

        :return: The group_id of this DesktopProcessInfo.
        :rtype: int
        """
        return self._group_id

    @group_id.setter
    def group_id(self, group_id):
        r"""Sets the group_id of this DesktopProcessInfo.

        进程组ID。

        :param group_id: The group_id of this DesktopProcessInfo.
        :type group_id: int
        """
        self._group_id = group_id

    @property
    def group_name(self):
        r"""Gets the group_name of this DesktopProcessInfo.

        进程组名称。

        :return: The group_name of this DesktopProcessInfo.
        :rtype: str
        """
        return self._group_name

    @group_name.setter
    def group_name(self, group_name):
        r"""Sets the group_name of this DesktopProcessInfo.

        进程组名称。

        :param group_name: The group_name of this DesktopProcessInfo.
        :type group_name: str
        """
        self._group_name = group_name

    @property
    def huawei_cloud_process(self):
        r"""Gets the huawei_cloud_process of this DesktopProcessInfo.

        是否为云桌面关键进程，1表示是，0表示否。

        :return: The huawei_cloud_process of this DesktopProcessInfo.
        :rtype: int
        """
        return self._huawei_cloud_process

    @huawei_cloud_process.setter
    def huawei_cloud_process(self, huawei_cloud_process):
        r"""Sets the huawei_cloud_process of this DesktopProcessInfo.

        是否为云桌面关键进程，1表示是，0表示否。

        :param huawei_cloud_process: The huawei_cloud_process of this DesktopProcessInfo.
        :type huawei_cloud_process: int
        """
        self._huawei_cloud_process = huawei_cloud_process

    @property
    def memory(self):
        r"""Gets the memory of this DesktopProcessInfo.

        :return: The memory of this DesktopProcessInfo.
        :rtype: :class:`huaweicloudsdkworkspace.v2.DesktopProcessMemoryInfo`
        """
        return self._memory

    @memory.setter
    def memory(self, memory):
        r"""Sets the memory of this DesktopProcessInfo.

        :param memory: The memory of this DesktopProcessInfo.
        :type memory: :class:`huaweicloudsdkworkspace.v2.DesktopProcessMemoryInfo`
        """
        self._memory = memory

    @property
    def disk(self):
        r"""Gets the disk of this DesktopProcessInfo.

        :return: The disk of this DesktopProcessInfo.
        :rtype: :class:`huaweicloudsdkworkspace.v2.DesktopProcessDiskInfo`
        """
        return self._disk

    @disk.setter
    def disk(self, disk):
        r"""Sets the disk of this DesktopProcessInfo.

        :param disk: The disk of this DesktopProcessInfo.
        :type disk: :class:`huaweicloudsdkworkspace.v2.DesktopProcessDiskInfo`
        """
        self._disk = disk

    @property
    def network(self):
        r"""Gets the network of this DesktopProcessInfo.

        :return: The network of this DesktopProcessInfo.
        :rtype: :class:`huaweicloudsdkworkspace.v2.DesktopProcessNetworkInfo`
        """
        return self._network

    @network.setter
    def network(self, network):
        r"""Sets the network of this DesktopProcessInfo.

        :param network: The network of this DesktopProcessInfo.
        :type network: :class:`huaweicloudsdkworkspace.v2.DesktopProcessNetworkInfo`
        """
        self._network = network

    @property
    def gpu(self):
        r"""Gets the gpu of this DesktopProcessInfo.

        :return: The gpu of this DesktopProcessInfo.
        :rtype: :class:`huaweicloudsdkworkspace.v2.DesktopProcessGpuInfo`
        """
        return self._gpu

    @gpu.setter
    def gpu(self, gpu):
        r"""Sets the gpu of this DesktopProcessInfo.

        :param gpu: The gpu of this DesktopProcessInfo.
        :type gpu: :class:`huaweicloudsdkworkspace.v2.DesktopProcessGpuInfo`
        """
        self._gpu = gpu

    @property
    def thread_count(self):
        r"""Gets the thread_count of this DesktopProcessInfo.

        线程数。

        :return: The thread_count of this DesktopProcessInfo.
        :rtype: int
        """
        return self._thread_count

    @thread_count.setter
    def thread_count(self, thread_count):
        r"""Sets the thread_count of this DesktopProcessInfo.

        线程数。

        :param thread_count: The thread_count of this DesktopProcessInfo.
        :type thread_count: int
        """
        self._thread_count = thread_count

    @property
    def handle_count(self):
        r"""Gets the handle_count of this DesktopProcessInfo.

        句柄数。

        :return: The handle_count of this DesktopProcessInfo.
        :rtype: int
        """
        return self._handle_count

    @handle_count.setter
    def handle_count(self, handle_count):
        r"""Sets the handle_count of this DesktopProcessInfo.

        句柄数。

        :param handle_count: The handle_count of this DesktopProcessInfo.
        :type handle_count: int
        """
        self._handle_count = handle_count

    @property
    def user(self):
        r"""Gets the user of this DesktopProcessInfo.

        进程所属用户。

        :return: The user of this DesktopProcessInfo.
        :rtype: str
        """
        return self._user

    @user.setter
    def user(self, user):
        r"""Sets the user of this DesktopProcessInfo.

        进程所属用户。

        :param user: The user of this DesktopProcessInfo.
        :type user: str
        """
        self._user = user

    @property
    def start_time(self):
        r"""Gets the start_time of this DesktopProcessInfo.

        进程启动时间，Unix时间戳，单位秒。

        :return: The start_time of this DesktopProcessInfo.
        :rtype: int
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this DesktopProcessInfo.

        进程启动时间，Unix时间戳，单位秒。

        :param start_time: The start_time of this DesktopProcessInfo.
        :type start_time: int
        """
        self._start_time = start_time

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, DesktopProcessInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
