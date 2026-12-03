# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreBrowserSessionRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'browser_id': 'str',
        'x_hw_agent_arts_code_interpreter_session_id': 'str'
    }

    attribute_map = {
        'browser_id': 'browser_id',
        'x_hw_agent_arts_code_interpreter_session_id': 'X-HW-AgentArts-Code-Interpreter-Session-Id'
    }

    def __init__(self, browser_id=None, x_hw_agent_arts_code_interpreter_session_id=None):
        r"""ShowCoreBrowserSessionRequest

        The model defined in huaweicloud sdk

        :param browser_id: **参数解释：** 浏览器标识符，用于路由和 WebSocket 路径。 **取值范围：** 不涉及。
        :type browser_id: str
        :param x_hw_agent_arts_code_interpreter_session_id: **参数解释：** 使用的代码解释器会话的唯一标识符。从StartCodeInterpreterSession接口返回获得。 **约束限制：** session_id不可为空，格式不合法返回400错误，会话不存在或已过期返回404错误。 **取值范围：** 由StartCodeInterpreterSession接口返回的session_id，由字母、数字、中划线、下划线组成，长度1-128字符。 **默认取值：** 不涉及。
        :type x_hw_agent_arts_code_interpreter_session_id: str
        """
        
        

        self._browser_id = None
        self._x_hw_agent_arts_code_interpreter_session_id = None
        self.discriminator = None

        self.browser_id = browser_id
        self.x_hw_agent_arts_code_interpreter_session_id = x_hw_agent_arts_code_interpreter_session_id

    @property
    def browser_id(self):
        r"""Gets the browser_id of this ShowCoreBrowserSessionRequest.

        **参数解释：** 浏览器标识符，用于路由和 WebSocket 路径。 **取值范围：** 不涉及。

        :return: The browser_id of this ShowCoreBrowserSessionRequest.
        :rtype: str
        """
        return self._browser_id

    @browser_id.setter
    def browser_id(self, browser_id):
        r"""Sets the browser_id of this ShowCoreBrowserSessionRequest.

        **参数解释：** 浏览器标识符，用于路由和 WebSocket 路径。 **取值范围：** 不涉及。

        :param browser_id: The browser_id of this ShowCoreBrowserSessionRequest.
        :type browser_id: str
        """
        self._browser_id = browser_id

    @property
    def x_hw_agent_arts_code_interpreter_session_id(self):
        r"""Gets the x_hw_agent_arts_code_interpreter_session_id of this ShowCoreBrowserSessionRequest.

        **参数解释：** 使用的代码解释器会话的唯一标识符。从StartCodeInterpreterSession接口返回获得。 **约束限制：** session_id不可为空，格式不合法返回400错误，会话不存在或已过期返回404错误。 **取值范围：** 由StartCodeInterpreterSession接口返回的session_id，由字母、数字、中划线、下划线组成，长度1-128字符。 **默认取值：** 不涉及。

        :return: The x_hw_agent_arts_code_interpreter_session_id of this ShowCoreBrowserSessionRequest.
        :rtype: str
        """
        return self._x_hw_agent_arts_code_interpreter_session_id

    @x_hw_agent_arts_code_interpreter_session_id.setter
    def x_hw_agent_arts_code_interpreter_session_id(self, x_hw_agent_arts_code_interpreter_session_id):
        r"""Sets the x_hw_agent_arts_code_interpreter_session_id of this ShowCoreBrowserSessionRequest.

        **参数解释：** 使用的代码解释器会话的唯一标识符。从StartCodeInterpreterSession接口返回获得。 **约束限制：** session_id不可为空，格式不合法返回400错误，会话不存在或已过期返回404错误。 **取值范围：** 由StartCodeInterpreterSession接口返回的session_id，由字母、数字、中划线、下划线组成，长度1-128字符。 **默认取值：** 不涉及。

        :param x_hw_agent_arts_code_interpreter_session_id: The x_hw_agent_arts_code_interpreter_session_id of this ShowCoreBrowserSessionRequest.
        :type x_hw_agent_arts_code_interpreter_session_id: str
        """
        self._x_hw_agent_arts_code_interpreter_session_id = x_hw_agent_arts_code_interpreter_session_id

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
        if not isinstance(other, ShowCoreBrowserSessionRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
