# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class QuerySkillInstallationEventsReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_id': 'str',
        'skill_id': 'str',
        'package_id': 'str',
        'action': 'str',
        'result': 'str',
        'start_time': 'str',
        'end_time': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'instance_id': 'instance_id',
        'skill_id': 'skill_id',
        'package_id': 'package_id',
        'action': 'action',
        'result': 'result',
        'start_time': 'start_time',
        'end_time': 'end_time',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, instance_id=None, skill_id=None, package_id=None, action=None, result=None, start_time=None, end_time=None, offset=None, limit=None):
        r"""QuerySkillInstallationEventsReq

        The model defined in huaweicloud sdk

        :param instance_id: 实例ID，查询该实例上所有技能的安装事件。
        :type instance_id: str
        :param skill_id: 技能ID，查询该技能在所有实例上的安装事件。
        :type skill_id: str
        :param package_id: 技能包ID，同时匹配 from_package_id 和 to_package_id。
        :type package_id: str
        :param action: 操作类型过滤。枚举值：INSTALL-安装，UNINSTALL-卸载，UPGRADE-升级，ROLLBACK-回滚
        :type action: str
        :param result: 操作结果过滤。枚举值：SUCCESS-成功，FAILED-失败
        :type result: str
        :param start_time: 操作发起时间起始（ISO8601格式，UTC时区）。
        :type start_time: str
        :param end_time: 操作发起时间截止（ISO8601格式，UTC时区）。
        :type end_time: str
        :param offset: 偏移量，默认0。
        :type offset: int
        :param limit: 分页大小，默认20，最大100。
        :type limit: int
        """
        
        

        self._instance_id = None
        self._skill_id = None
        self._package_id = None
        self._action = None
        self._result = None
        self._start_time = None
        self._end_time = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        if instance_id is not None:
            self.instance_id = instance_id
        if skill_id is not None:
            self.skill_id = skill_id
        if package_id is not None:
            self.package_id = package_id
        if action is not None:
            self.action = action
        if result is not None:
            self.result = result
        if start_time is not None:
            self.start_time = start_time
        if end_time is not None:
            self.end_time = end_time
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def instance_id(self):
        r"""Gets the instance_id of this QuerySkillInstallationEventsReq.

        实例ID，查询该实例上所有技能的安装事件。

        :return: The instance_id of this QuerySkillInstallationEventsReq.
        :rtype: str
        """
        return self._instance_id

    @instance_id.setter
    def instance_id(self, instance_id):
        r"""Sets the instance_id of this QuerySkillInstallationEventsReq.

        实例ID，查询该实例上所有技能的安装事件。

        :param instance_id: The instance_id of this QuerySkillInstallationEventsReq.
        :type instance_id: str
        """
        self._instance_id = instance_id

    @property
    def skill_id(self):
        r"""Gets the skill_id of this QuerySkillInstallationEventsReq.

        技能ID，查询该技能在所有实例上的安装事件。

        :return: The skill_id of this QuerySkillInstallationEventsReq.
        :rtype: str
        """
        return self._skill_id

    @skill_id.setter
    def skill_id(self, skill_id):
        r"""Sets the skill_id of this QuerySkillInstallationEventsReq.

        技能ID，查询该技能在所有实例上的安装事件。

        :param skill_id: The skill_id of this QuerySkillInstallationEventsReq.
        :type skill_id: str
        """
        self._skill_id = skill_id

    @property
    def package_id(self):
        r"""Gets the package_id of this QuerySkillInstallationEventsReq.

        技能包ID，同时匹配 from_package_id 和 to_package_id。

        :return: The package_id of this QuerySkillInstallationEventsReq.
        :rtype: str
        """
        return self._package_id

    @package_id.setter
    def package_id(self, package_id):
        r"""Sets the package_id of this QuerySkillInstallationEventsReq.

        技能包ID，同时匹配 from_package_id 和 to_package_id。

        :param package_id: The package_id of this QuerySkillInstallationEventsReq.
        :type package_id: str
        """
        self._package_id = package_id

    @property
    def action(self):
        r"""Gets the action of this QuerySkillInstallationEventsReq.

        操作类型过滤。枚举值：INSTALL-安装，UNINSTALL-卸载，UPGRADE-升级，ROLLBACK-回滚

        :return: The action of this QuerySkillInstallationEventsReq.
        :rtype: str
        """
        return self._action

    @action.setter
    def action(self, action):
        r"""Sets the action of this QuerySkillInstallationEventsReq.

        操作类型过滤。枚举值：INSTALL-安装，UNINSTALL-卸载，UPGRADE-升级，ROLLBACK-回滚

        :param action: The action of this QuerySkillInstallationEventsReq.
        :type action: str
        """
        self._action = action

    @property
    def result(self):
        r"""Gets the result of this QuerySkillInstallationEventsReq.

        操作结果过滤。枚举值：SUCCESS-成功，FAILED-失败

        :return: The result of this QuerySkillInstallationEventsReq.
        :rtype: str
        """
        return self._result

    @result.setter
    def result(self, result):
        r"""Sets the result of this QuerySkillInstallationEventsReq.

        操作结果过滤。枚举值：SUCCESS-成功，FAILED-失败

        :param result: The result of this QuerySkillInstallationEventsReq.
        :type result: str
        """
        self._result = result

    @property
    def start_time(self):
        r"""Gets the start_time of this QuerySkillInstallationEventsReq.

        操作发起时间起始（ISO8601格式，UTC时区）。

        :return: The start_time of this QuerySkillInstallationEventsReq.
        :rtype: str
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this QuerySkillInstallationEventsReq.

        操作发起时间起始（ISO8601格式，UTC时区）。

        :param start_time: The start_time of this QuerySkillInstallationEventsReq.
        :type start_time: str
        """
        self._start_time = start_time

    @property
    def end_time(self):
        r"""Gets the end_time of this QuerySkillInstallationEventsReq.

        操作发起时间截止（ISO8601格式，UTC时区）。

        :return: The end_time of this QuerySkillInstallationEventsReq.
        :rtype: str
        """
        return self._end_time

    @end_time.setter
    def end_time(self, end_time):
        r"""Sets the end_time of this QuerySkillInstallationEventsReq.

        操作发起时间截止（ISO8601格式，UTC时区）。

        :param end_time: The end_time of this QuerySkillInstallationEventsReq.
        :type end_time: str
        """
        self._end_time = end_time

    @property
    def offset(self):
        r"""Gets the offset of this QuerySkillInstallationEventsReq.

        偏移量，默认0。

        :return: The offset of this QuerySkillInstallationEventsReq.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this QuerySkillInstallationEventsReq.

        偏移量，默认0。

        :param offset: The offset of this QuerySkillInstallationEventsReq.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this QuerySkillInstallationEventsReq.

        分页大小，默认20，最大100。

        :return: The limit of this QuerySkillInstallationEventsReq.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this QuerySkillInstallationEventsReq.

        分页大小，默认20，最大100。

        :param limit: The limit of this QuerySkillInstallationEventsReq.
        :type limit: int
        """
        self._limit = limit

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
        if not isinstance(other, QuerySkillInstallationEventsReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
