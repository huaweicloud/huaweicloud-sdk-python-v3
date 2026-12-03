# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreBrowserSessionResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'session_id': 'str',
        'session_name': 'str',
        'status': 'str',
        'created_at': 'str',
        'updated_at': 'str',
        'proxy_configuration': 'str',
        'profile_id': 'str'
    }

    attribute_map = {
        'session_id': 'session_id',
        'session_name': 'session_name',
        'status': 'status',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'proxy_configuration': 'proxy_configuration',
        'profile_id': 'profile_id'
    }

    def __init__(self, session_id=None, session_name=None, status=None, created_at=None, updated_at=None, proxy_configuration=None, profile_id=None):
        r"""ShowCoreBrowserSessionResponse

        The model defined in huaweicloud sdk

        :param session_id: **参数解释：** 会话的ID。 **取值范围：** 符合正则：^[a-zA-Z0-9_-]+$, 长度1~128。
        :type session_id: str
        :param session_name: **参数解释：** 会话名称。 **取值范围：** 符合正则条件 ^[a-zA-Z0-9_-]+$，即仅允许字母、数字、中划线、下划线组成，字符长度 1-128。
        :type session_name: str
        :param status: **参数解释：** 会话状态。 **取值范围：** - RUNNING：运行中。 - TERMINATING：终止中。 - TERMINATED：已终止。
        :type status: str
        :param created_at: **参数解释：** 创建时间。 **取值范围：** 不涉及。
        :type created_at: str
        :param updated_at: **参数解释：** 上次更新时间。 **取值范围：** ISO 8601格式日期时间字符串。
        :type updated_at: str
        :param proxy_configuration: **参数解释：** 代理配置。 **取值范围：** 不涉及。
        :type proxy_configuration: str
        :param profile_id: **参数解释：** 关联配置文件ID。 **取值范围：** 不涉及。
        :type profile_id: str
        """
        
        super().__init__()

        self._session_id = None
        self._session_name = None
        self._status = None
        self._created_at = None
        self._updated_at = None
        self._proxy_configuration = None
        self._profile_id = None
        self.discriminator = None

        if session_id is not None:
            self.session_id = session_id
        if session_name is not None:
            self.session_name = session_name
        if status is not None:
            self.status = status
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if proxy_configuration is not None:
            self.proxy_configuration = proxy_configuration
        if profile_id is not None:
            self.profile_id = profile_id

    @property
    def session_id(self):
        r"""Gets the session_id of this ShowCoreBrowserSessionResponse.

        **参数解释：** 会话的ID。 **取值范围：** 符合正则：^[a-zA-Z0-9_-]+$, 长度1~128。

        :return: The session_id of this ShowCoreBrowserSessionResponse.
        :rtype: str
        """
        return self._session_id

    @session_id.setter
    def session_id(self, session_id):
        r"""Sets the session_id of this ShowCoreBrowserSessionResponse.

        **参数解释：** 会话的ID。 **取值范围：** 符合正则：^[a-zA-Z0-9_-]+$, 长度1~128。

        :param session_id: The session_id of this ShowCoreBrowserSessionResponse.
        :type session_id: str
        """
        self._session_id = session_id

    @property
    def session_name(self):
        r"""Gets the session_name of this ShowCoreBrowserSessionResponse.

        **参数解释：** 会话名称。 **取值范围：** 符合正则条件 ^[a-zA-Z0-9_-]+$，即仅允许字母、数字、中划线、下划线组成，字符长度 1-128。

        :return: The session_name of this ShowCoreBrowserSessionResponse.
        :rtype: str
        """
        return self._session_name

    @session_name.setter
    def session_name(self, session_name):
        r"""Sets the session_name of this ShowCoreBrowserSessionResponse.

        **参数解释：** 会话名称。 **取值范围：** 符合正则条件 ^[a-zA-Z0-9_-]+$，即仅允许字母、数字、中划线、下划线组成，字符长度 1-128。

        :param session_name: The session_name of this ShowCoreBrowserSessionResponse.
        :type session_name: str
        """
        self._session_name = session_name

    @property
    def status(self):
        r"""Gets the status of this ShowCoreBrowserSessionResponse.

        **参数解释：** 会话状态。 **取值范围：** - RUNNING：运行中。 - TERMINATING：终止中。 - TERMINATED：已终止。

        :return: The status of this ShowCoreBrowserSessionResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ShowCoreBrowserSessionResponse.

        **参数解释：** 会话状态。 **取值范围：** - RUNNING：运行中。 - TERMINATING：终止中。 - TERMINATED：已终止。

        :param status: The status of this ShowCoreBrowserSessionResponse.
        :type status: str
        """
        self._status = status

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowCoreBrowserSessionResponse.

        **参数解释：** 创建时间。 **取值范围：** 不涉及。

        :return: The created_at of this ShowCoreBrowserSessionResponse.
        :rtype: str
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowCoreBrowserSessionResponse.

        **参数解释：** 创建时间。 **取值范围：** 不涉及。

        :param created_at: The created_at of this ShowCoreBrowserSessionResponse.
        :type created_at: str
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowCoreBrowserSessionResponse.

        **参数解释：** 上次更新时间。 **取值范围：** ISO 8601格式日期时间字符串。

        :return: The updated_at of this ShowCoreBrowserSessionResponse.
        :rtype: str
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowCoreBrowserSessionResponse.

        **参数解释：** 上次更新时间。 **取值范围：** ISO 8601格式日期时间字符串。

        :param updated_at: The updated_at of this ShowCoreBrowserSessionResponse.
        :type updated_at: str
        """
        self._updated_at = updated_at

    @property
    def proxy_configuration(self):
        r"""Gets the proxy_configuration of this ShowCoreBrowserSessionResponse.

        **参数解释：** 代理配置。 **取值范围：** 不涉及。

        :return: The proxy_configuration of this ShowCoreBrowserSessionResponse.
        :rtype: str
        """
        return self._proxy_configuration

    @proxy_configuration.setter
    def proxy_configuration(self, proxy_configuration):
        r"""Sets the proxy_configuration of this ShowCoreBrowserSessionResponse.

        **参数解释：** 代理配置。 **取值范围：** 不涉及。

        :param proxy_configuration: The proxy_configuration of this ShowCoreBrowserSessionResponse.
        :type proxy_configuration: str
        """
        self._proxy_configuration = proxy_configuration

    @property
    def profile_id(self):
        r"""Gets the profile_id of this ShowCoreBrowserSessionResponse.

        **参数解释：** 关联配置文件ID。 **取值范围：** 不涉及。

        :return: The profile_id of this ShowCoreBrowserSessionResponse.
        :rtype: str
        """
        return self._profile_id

    @profile_id.setter
    def profile_id(self, profile_id):
        r"""Sets the profile_id of this ShowCoreBrowserSessionResponse.

        **参数解释：** 关联配置文件ID。 **取值范围：** 不涉及。

        :param profile_id: The profile_id of this ShowCoreBrowserSessionResponse.
        :type profile_id: str
        """
        self._profile_id = profile_id

    def to_dict(self):
        import warnings
        warnings.warn("ShowCoreBrowserSessionResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowCoreBrowserSessionResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
