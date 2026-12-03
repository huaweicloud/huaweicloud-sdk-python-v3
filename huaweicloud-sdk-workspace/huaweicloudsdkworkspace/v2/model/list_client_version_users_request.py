# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListClientVersionUsersRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'client_version': 'str',
        'os_type': 'str',
        'user_name': 'str',
        'client_ip': 'str',
        'client_mac': 'str',
        'last_connect_time_start': 'str',
        'last_connect_time_end': 'str',
        'offset': 'int',
        'limit': 'int',
        'timezone': 'str'
    }

    attribute_map = {
        'client_version': 'client_version',
        'os_type': 'os_type',
        'user_name': 'user_name',
        'client_ip': 'client_ip',
        'client_mac': 'client_mac',
        'last_connect_time_start': 'last_connect_time_start',
        'last_connect_time_end': 'last_connect_time_end',
        'offset': 'offset',
        'limit': 'limit',
        'timezone': 'timezone'
    }

    def __init__(self, client_version=None, os_type=None, user_name=None, client_ip=None, client_mac=None, last_connect_time_start=None, last_connect_time_end=None, offset=None, limit=None, timezone=None):
        r"""ListClientVersionUsersRequest

        The model defined in huaweicloud sdk

        :param client_version: 客户端版本号。
        :type client_version: str
        :param os_type: 操作系统类型（Linux/Windows/Android/Mac），代码层校验。
        :type os_type: str
        :param user_name: 用户名（模糊匹配，不含@domain后缀）。
        :type user_name: str
        :param client_ip: 终端IP（精确匹配）。
        :type client_ip: str
        :param client_mac: 终端MAC地址（精确匹配）。
        :type client_mac: str
        :param last_connect_time_start: 最后连接时间起始（UTC ISO 8601格式，如2026-07-10T03:52:37Z）。
        :type last_connect_time_start: str
        :param last_connect_time_end: 最后连接时间结束（UTC ISO 8601格式，如2026-07-10T03:52:37Z）。
        :type last_connect_time_end: str
        :param offset: 分页偏移量。
        :type offset: int
        :param limit: 分页大小。
        :type limit: int
        :param timezone: 时区标识（IANA时区ID，如 Asia/Shanghai；或UTC偏移，如 +08:00）。不传时last_login_time按UTC返回，传入时按指定时区转换。
        :type timezone: str
        """
        
        

        self._client_version = None
        self._os_type = None
        self._user_name = None
        self._client_ip = None
        self._client_mac = None
        self._last_connect_time_start = None
        self._last_connect_time_end = None
        self._offset = None
        self._limit = None
        self._timezone = None
        self.discriminator = None

        self.client_version = client_version
        self.os_type = os_type
        if user_name is not None:
            self.user_name = user_name
        if client_ip is not None:
            self.client_ip = client_ip
        if client_mac is not None:
            self.client_mac = client_mac
        if last_connect_time_start is not None:
            self.last_connect_time_start = last_connect_time_start
        if last_connect_time_end is not None:
            self.last_connect_time_end = last_connect_time_end
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit
        if timezone is not None:
            self.timezone = timezone

    @property
    def client_version(self):
        r"""Gets the client_version of this ListClientVersionUsersRequest.

        客户端版本号。

        :return: The client_version of this ListClientVersionUsersRequest.
        :rtype: str
        """
        return self._client_version

    @client_version.setter
    def client_version(self, client_version):
        r"""Sets the client_version of this ListClientVersionUsersRequest.

        客户端版本号。

        :param client_version: The client_version of this ListClientVersionUsersRequest.
        :type client_version: str
        """
        self._client_version = client_version

    @property
    def os_type(self):
        r"""Gets the os_type of this ListClientVersionUsersRequest.

        操作系统类型（Linux/Windows/Android/Mac），代码层校验。

        :return: The os_type of this ListClientVersionUsersRequest.
        :rtype: str
        """
        return self._os_type

    @os_type.setter
    def os_type(self, os_type):
        r"""Sets the os_type of this ListClientVersionUsersRequest.

        操作系统类型（Linux/Windows/Android/Mac），代码层校验。

        :param os_type: The os_type of this ListClientVersionUsersRequest.
        :type os_type: str
        """
        self._os_type = os_type

    @property
    def user_name(self):
        r"""Gets the user_name of this ListClientVersionUsersRequest.

        用户名（模糊匹配，不含@domain后缀）。

        :return: The user_name of this ListClientVersionUsersRequest.
        :rtype: str
        """
        return self._user_name

    @user_name.setter
    def user_name(self, user_name):
        r"""Sets the user_name of this ListClientVersionUsersRequest.

        用户名（模糊匹配，不含@domain后缀）。

        :param user_name: The user_name of this ListClientVersionUsersRequest.
        :type user_name: str
        """
        self._user_name = user_name

    @property
    def client_ip(self):
        r"""Gets the client_ip of this ListClientVersionUsersRequest.

        终端IP（精确匹配）。

        :return: The client_ip of this ListClientVersionUsersRequest.
        :rtype: str
        """
        return self._client_ip

    @client_ip.setter
    def client_ip(self, client_ip):
        r"""Sets the client_ip of this ListClientVersionUsersRequest.

        终端IP（精确匹配）。

        :param client_ip: The client_ip of this ListClientVersionUsersRequest.
        :type client_ip: str
        """
        self._client_ip = client_ip

    @property
    def client_mac(self):
        r"""Gets the client_mac of this ListClientVersionUsersRequest.

        终端MAC地址（精确匹配）。

        :return: The client_mac of this ListClientVersionUsersRequest.
        :rtype: str
        """
        return self._client_mac

    @client_mac.setter
    def client_mac(self, client_mac):
        r"""Sets the client_mac of this ListClientVersionUsersRequest.

        终端MAC地址（精确匹配）。

        :param client_mac: The client_mac of this ListClientVersionUsersRequest.
        :type client_mac: str
        """
        self._client_mac = client_mac

    @property
    def last_connect_time_start(self):
        r"""Gets the last_connect_time_start of this ListClientVersionUsersRequest.

        最后连接时间起始（UTC ISO 8601格式，如2026-07-10T03:52:37Z）。

        :return: The last_connect_time_start of this ListClientVersionUsersRequest.
        :rtype: str
        """
        return self._last_connect_time_start

    @last_connect_time_start.setter
    def last_connect_time_start(self, last_connect_time_start):
        r"""Sets the last_connect_time_start of this ListClientVersionUsersRequest.

        最后连接时间起始（UTC ISO 8601格式，如2026-07-10T03:52:37Z）。

        :param last_connect_time_start: The last_connect_time_start of this ListClientVersionUsersRequest.
        :type last_connect_time_start: str
        """
        self._last_connect_time_start = last_connect_time_start

    @property
    def last_connect_time_end(self):
        r"""Gets the last_connect_time_end of this ListClientVersionUsersRequest.

        最后连接时间结束（UTC ISO 8601格式，如2026-07-10T03:52:37Z）。

        :return: The last_connect_time_end of this ListClientVersionUsersRequest.
        :rtype: str
        """
        return self._last_connect_time_end

    @last_connect_time_end.setter
    def last_connect_time_end(self, last_connect_time_end):
        r"""Sets the last_connect_time_end of this ListClientVersionUsersRequest.

        最后连接时间结束（UTC ISO 8601格式，如2026-07-10T03:52:37Z）。

        :param last_connect_time_end: The last_connect_time_end of this ListClientVersionUsersRequest.
        :type last_connect_time_end: str
        """
        self._last_connect_time_end = last_connect_time_end

    @property
    def offset(self):
        r"""Gets the offset of this ListClientVersionUsersRequest.

        分页偏移量。

        :return: The offset of this ListClientVersionUsersRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListClientVersionUsersRequest.

        分页偏移量。

        :param offset: The offset of this ListClientVersionUsersRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListClientVersionUsersRequest.

        分页大小。

        :return: The limit of this ListClientVersionUsersRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListClientVersionUsersRequest.

        分页大小。

        :param limit: The limit of this ListClientVersionUsersRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def timezone(self):
        r"""Gets the timezone of this ListClientVersionUsersRequest.

        时区标识（IANA时区ID，如 Asia/Shanghai；或UTC偏移，如 +08:00）。不传时last_login_time按UTC返回，传入时按指定时区转换。

        :return: The timezone of this ListClientVersionUsersRequest.
        :rtype: str
        """
        return self._timezone

    @timezone.setter
    def timezone(self, timezone):
        r"""Sets the timezone of this ListClientVersionUsersRequest.

        时区标识（IANA时区ID，如 Asia/Shanghai；或UTC偏移，如 +08:00）。不传时last_login_time按UTC返回，传入时按指定时区转换。

        :param timezone: The timezone of this ListClientVersionUsersRequest.
        :type timezone: str
        """
        self._timezone = timezone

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
        if not isinstance(other, ListClientVersionUsersRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
