# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ToolSessionBasic:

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
        'created_at': 'str'
    }

    attribute_map = {
        'session_id': 'session_id',
        'session_name': 'session_name',
        'status': 'status',
        'created_at': 'created_at'
    }

    def __init__(self, session_id=None, session_name=None, status=None, created_at=None):
        r"""ToolSessionBasic

        The model defined in huaweicloud sdk

        :param session_id: **参数解释：** 会话的ID。 **取值范围：** 符合正则：^[a-zA-Z0-9_-]+$, 长度1~128。
        :type session_id: str
        :param session_name: **参数解释：** 会话名称。 **取值范围：** 符合正则条件 ^[a-zA-Z0-9_-]+$，即仅允许字母、数字、中划线、下划线组成，字符长度 1-128。
        :type session_name: str
        :param status: **参数解释：** 会话状态。 **取值范围：** - RUNNING：运行中。 - TERMINATING：终止中。 - TERMINATED：已终止。
        :type status: str
        :param created_at: **参数解释：** 创建时间。 **取值范围：** 不涉及。
        :type created_at: str
        """
        
        

        self._session_id = None
        self._session_name = None
        self._status = None
        self._created_at = None
        self.discriminator = None

        if session_id is not None:
            self.session_id = session_id
        if session_name is not None:
            self.session_name = session_name
        if status is not None:
            self.status = status
        if created_at is not None:
            self.created_at = created_at

    @property
    def session_id(self):
        r"""Gets the session_id of this ToolSessionBasic.

        **参数解释：** 会话的ID。 **取值范围：** 符合正则：^[a-zA-Z0-9_-]+$, 长度1~128。

        :return: The session_id of this ToolSessionBasic.
        :rtype: str
        """
        return self._session_id

    @session_id.setter
    def session_id(self, session_id):
        r"""Sets the session_id of this ToolSessionBasic.

        **参数解释：** 会话的ID。 **取值范围：** 符合正则：^[a-zA-Z0-9_-]+$, 长度1~128。

        :param session_id: The session_id of this ToolSessionBasic.
        :type session_id: str
        """
        self._session_id = session_id

    @property
    def session_name(self):
        r"""Gets the session_name of this ToolSessionBasic.

        **参数解释：** 会话名称。 **取值范围：** 符合正则条件 ^[a-zA-Z0-9_-]+$，即仅允许字母、数字、中划线、下划线组成，字符长度 1-128。

        :return: The session_name of this ToolSessionBasic.
        :rtype: str
        """
        return self._session_name

    @session_name.setter
    def session_name(self, session_name):
        r"""Sets the session_name of this ToolSessionBasic.

        **参数解释：** 会话名称。 **取值范围：** 符合正则条件 ^[a-zA-Z0-9_-]+$，即仅允许字母、数字、中划线、下划线组成，字符长度 1-128。

        :param session_name: The session_name of this ToolSessionBasic.
        :type session_name: str
        """
        self._session_name = session_name

    @property
    def status(self):
        r"""Gets the status of this ToolSessionBasic.

        **参数解释：** 会话状态。 **取值范围：** - RUNNING：运行中。 - TERMINATING：终止中。 - TERMINATED：已终止。

        :return: The status of this ToolSessionBasic.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ToolSessionBasic.

        **参数解释：** 会话状态。 **取值范围：** - RUNNING：运行中。 - TERMINATING：终止中。 - TERMINATED：已终止。

        :param status: The status of this ToolSessionBasic.
        :type status: str
        """
        self._status = status

    @property
    def created_at(self):
        r"""Gets the created_at of this ToolSessionBasic.

        **参数解释：** 创建时间。 **取值范围：** 不涉及。

        :return: The created_at of this ToolSessionBasic.
        :rtype: str
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ToolSessionBasic.

        **参数解释：** 创建时间。 **取值范围：** 不涉及。

        :param created_at: The created_at of this ToolSessionBasic.
        :type created_at: str
        """
        self._created_at = created_at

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
        if not isinstance(other, ToolSessionBasic):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
