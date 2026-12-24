# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Event:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'state': 'str',
        'not_before': 'str',
        'not_after': 'str',
        'not_before_deadline': 'str',
        'description': 'str',
        'execute_options': 'EventExecuteOptions'
    }

    attribute_map = {
        'type': 'type',
        'state': 'state',
        'not_before': 'not_before',
        'not_after': 'not_after',
        'not_before_deadline': 'not_before_deadline',
        'description': 'description',
        'execute_options': 'execute_options'
    }

    def __init__(self, type=None, state=None, not_before=None, not_after=None, not_before_deadline=None, description=None, execute_options=None):
        r"""Event

        The model defined in huaweicloud sdk

        :param type: 事件类型
        :type type: str
        :param state: 事件状态
        :type state: str
        :param not_before: 事件计划执行开始时间
        :type not_before: str
        :param not_after: 事件计划执行完成时间
        :type not_after: str
        :param not_before_deadline: 事件计划执行开始时间deadline
        :type not_before_deadline: str
        :param description: 事件描述
        :type description: str
        :param execute_options: 
        :type execute_options: :class:`huaweicloudsdkecs.v2.EventExecuteOptions`
        """
        
        

        self._type = None
        self._state = None
        self._not_before = None
        self._not_after = None
        self._not_before_deadline = None
        self._description = None
        self._execute_options = None
        self.discriminator = None

        self.type = type
        self.state = state
        if not_before is not None:
            self.not_before = not_before
        if not_after is not None:
            self.not_after = not_after
        if not_before_deadline is not None:
            self.not_before_deadline = not_before_deadline
        self.description = description
        if execute_options is not None:
            self.execute_options = execute_options

    @property
    def type(self):
        r"""Gets the type of this Event.

        事件类型

        :return: The type of this Event.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this Event.

        事件类型

        :param type: The type of this Event.
        :type type: str
        """
        self._type = type

    @property
    def state(self):
        r"""Gets the state of this Event.

        事件状态

        :return: The state of this Event.
        :rtype: str
        """
        return self._state

    @state.setter
    def state(self, state):
        r"""Sets the state of this Event.

        事件状态

        :param state: The state of this Event.
        :type state: str
        """
        self._state = state

    @property
    def not_before(self):
        r"""Gets the not_before of this Event.

        事件计划执行开始时间

        :return: The not_before of this Event.
        :rtype: str
        """
        return self._not_before

    @not_before.setter
    def not_before(self, not_before):
        r"""Sets the not_before of this Event.

        事件计划执行开始时间

        :param not_before: The not_before of this Event.
        :type not_before: str
        """
        self._not_before = not_before

    @property
    def not_after(self):
        r"""Gets the not_after of this Event.

        事件计划执行完成时间

        :return: The not_after of this Event.
        :rtype: str
        """
        return self._not_after

    @not_after.setter
    def not_after(self, not_after):
        r"""Sets the not_after of this Event.

        事件计划执行完成时间

        :param not_after: The not_after of this Event.
        :type not_after: str
        """
        self._not_after = not_after

    @property
    def not_before_deadline(self):
        r"""Gets the not_before_deadline of this Event.

        事件计划执行开始时间deadline

        :return: The not_before_deadline of this Event.
        :rtype: str
        """
        return self._not_before_deadline

    @not_before_deadline.setter
    def not_before_deadline(self, not_before_deadline):
        r"""Sets the not_before_deadline of this Event.

        事件计划执行开始时间deadline

        :param not_before_deadline: The not_before_deadline of this Event.
        :type not_before_deadline: str
        """
        self._not_before_deadline = not_before_deadline

    @property
    def description(self):
        r"""Gets the description of this Event.

        事件描述

        :return: The description of this Event.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this Event.

        事件描述

        :param description: The description of this Event.
        :type description: str
        """
        self._description = description

    @property
    def execute_options(self):
        r"""Gets the execute_options of this Event.

        :return: The execute_options of this Event.
        :rtype: :class:`huaweicloudsdkecs.v2.EventExecuteOptions`
        """
        return self._execute_options

    @execute_options.setter
    def execute_options(self, execute_options):
        r"""Sets the execute_options of this Event.

        :param execute_options: The execute_options of this Event.
        :type execute_options: :class:`huaweicloudsdkecs.v2.EventExecuteOptions`
        """
        self._execute_options = execute_options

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
        if not isinstance(other, Event):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
