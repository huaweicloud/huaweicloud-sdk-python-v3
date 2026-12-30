# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListFactorySupplementDataDayInstancesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'workspace': 'str',
        'x_project_id': 'str',
        'instance_name': 'str',
        'day': 'int',
        'zone_string': 'str',
        'status': 'str',
        'job_name': 'str',
        'page': 'int',
        'size': 'int'
    }

    attribute_map = {
        'workspace': 'workspace',
        'x_project_id': 'X-Project-Id',
        'instance_name': 'instance_name',
        'day': 'day',
        'zone_string': 'zone_string',
        'status': 'status',
        'job_name': 'job_name',
        'page': 'page',
        'size': 'size'
    }

    def __init__(self, workspace=None, x_project_id=None, instance_name=None, day=None, zone_string=None, status=None, job_name=None, page=None, size=None):
        r"""ListFactorySupplementDataDayInstancesRequest

        The model defined in huaweicloud sdk

        :param workspace: 工作空间ID，获取方法请参见[实例ID和工作空间ID](dataartsstudio_02_0350.xml)。
        :type workspace: str
        :param x_project_id: 项目ID，获取方法请参见[项目ID和账号ID](projectid_accountid.xml)。  多project场景采用AK/SK认证的接口请求，则该字段必选。
        :type x_project_id: str
        :param instance_name: **参数解释**： 补数据实例名称。指定要查询作业实例列表的目标补数据实例名称，可通过\&quot;查询补数据实例列表\&quot;接口获取。 **约束限制**： 不涉及。 **取值范围**： 长度为1~128个字符。 **默认取值**： 不涉及。
        :type instance_name: str
        :param day: **参数解释**： 补数据业务日期，13位毫秒时间戳（当天0点）。可通过\&quot;查询补数据实例的天列表\&quot;接口获取。 **约束限制**： 不涉及。 **取值范围**： 13位毫秒时间戳，当天0点整。 **默认取值**： 不涉及。
        :type day: int
        :param zone_string: **参数解释**： 时区偏移，用于按指定时区解释补数据业务日期。 **约束限制**： 必须传入。 **取值范围**： 形如+08:00的时区偏移，长度为1~6个字符，URL编码为%2B08:00。 **默认取值**： 不涉及。
        :type zone_string: str
        :param status: **参数解释**： 实例运行状态，用于筛选指定状态的作业实例。 **约束限制**： 不涉及。 **取值范围**： 长度为0~32个字符，取值如下： - waiting：等待运行。 - running：运行中。 - success：运行成功。 - fail：运行失败。 - running-exception：运行异常。 - pause：暂停。 - manual-stop：取消。 - freeze：冻结。 - skip-by-depend：跳过。 不传入该参数时查询所有状态。 **默认取值**： 不涉及。
        :type status: str
        :param job_name: **参数解释**： 作业名称，用于筛选指定作业的实例。 **约束限制**： 不涉及。 **取值范围**： 长度为0~128个字符。 **默认取值**： 不涉及。
        :type job_name: str
        :param page: **参数解释**： 分页列表的起始页，指定返回第几页的数据。 **约束限制**： 不涉及。 **取值范围**： 大于等于0的整数。 **默认取值**： 0。
        :type page: int
        :param size: **参数解释**： 分页返回结果，指定每页最大记录数。 **约束限制**： 不涉及。 **取值范围**： 1~1000的整数。 **默认取值**： 20。
        :type size: int
        """
        
        

        self._workspace = None
        self._x_project_id = None
        self._instance_name = None
        self._day = None
        self._zone_string = None
        self._status = None
        self._job_name = None
        self._page = None
        self._size = None
        self.discriminator = None

        self.workspace = workspace
        if x_project_id is not None:
            self.x_project_id = x_project_id
        self.instance_name = instance_name
        self.day = day
        self.zone_string = zone_string
        if status is not None:
            self.status = status
        if job_name is not None:
            self.job_name = job_name
        if page is not None:
            self.page = page
        if size is not None:
            self.size = size

    @property
    def workspace(self):
        r"""Gets the workspace of this ListFactorySupplementDataDayInstancesRequest.

        工作空间ID，获取方法请参见[实例ID和工作空间ID](dataartsstudio_02_0350.xml)。

        :return: The workspace of this ListFactorySupplementDataDayInstancesRequest.
        :rtype: str
        """
        return self._workspace

    @workspace.setter
    def workspace(self, workspace):
        r"""Sets the workspace of this ListFactorySupplementDataDayInstancesRequest.

        工作空间ID，获取方法请参见[实例ID和工作空间ID](dataartsstudio_02_0350.xml)。

        :param workspace: The workspace of this ListFactorySupplementDataDayInstancesRequest.
        :type workspace: str
        """
        self._workspace = workspace

    @property
    def x_project_id(self):
        r"""Gets the x_project_id of this ListFactorySupplementDataDayInstancesRequest.

        项目ID，获取方法请参见[项目ID和账号ID](projectid_accountid.xml)。  多project场景采用AK/SK认证的接口请求，则该字段必选。

        :return: The x_project_id of this ListFactorySupplementDataDayInstancesRequest.
        :rtype: str
        """
        return self._x_project_id

    @x_project_id.setter
    def x_project_id(self, x_project_id):
        r"""Sets the x_project_id of this ListFactorySupplementDataDayInstancesRequest.

        项目ID，获取方法请参见[项目ID和账号ID](projectid_accountid.xml)。  多project场景采用AK/SK认证的接口请求，则该字段必选。

        :param x_project_id: The x_project_id of this ListFactorySupplementDataDayInstancesRequest.
        :type x_project_id: str
        """
        self._x_project_id = x_project_id

    @property
    def instance_name(self):
        r"""Gets the instance_name of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 补数据实例名称。指定要查询作业实例列表的目标补数据实例名称，可通过\"查询补数据实例列表\"接口获取。 **约束限制**： 不涉及。 **取值范围**： 长度为1~128个字符。 **默认取值**： 不涉及。

        :return: The instance_name of this ListFactorySupplementDataDayInstancesRequest.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 补数据实例名称。指定要查询作业实例列表的目标补数据实例名称，可通过\"查询补数据实例列表\"接口获取。 **约束限制**： 不涉及。 **取值范围**： 长度为1~128个字符。 **默认取值**： 不涉及。

        :param instance_name: The instance_name of this ListFactorySupplementDataDayInstancesRequest.
        :type instance_name: str
        """
        self._instance_name = instance_name

    @property
    def day(self):
        r"""Gets the day of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 补数据业务日期，13位毫秒时间戳（当天0点）。可通过\"查询补数据实例的天列表\"接口获取。 **约束限制**： 不涉及。 **取值范围**： 13位毫秒时间戳，当天0点整。 **默认取值**： 不涉及。

        :return: The day of this ListFactorySupplementDataDayInstancesRequest.
        :rtype: int
        """
        return self._day

    @day.setter
    def day(self, day):
        r"""Sets the day of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 补数据业务日期，13位毫秒时间戳（当天0点）。可通过\"查询补数据实例的天列表\"接口获取。 **约束限制**： 不涉及。 **取值范围**： 13位毫秒时间戳，当天0点整。 **默认取值**： 不涉及。

        :param day: The day of this ListFactorySupplementDataDayInstancesRequest.
        :type day: int
        """
        self._day = day

    @property
    def zone_string(self):
        r"""Gets the zone_string of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 时区偏移，用于按指定时区解释补数据业务日期。 **约束限制**： 必须传入。 **取值范围**： 形如+08:00的时区偏移，长度为1~6个字符，URL编码为%2B08:00。 **默认取值**： 不涉及。

        :return: The zone_string of this ListFactorySupplementDataDayInstancesRequest.
        :rtype: str
        """
        return self._zone_string

    @zone_string.setter
    def zone_string(self, zone_string):
        r"""Sets the zone_string of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 时区偏移，用于按指定时区解释补数据业务日期。 **约束限制**： 必须传入。 **取值范围**： 形如+08:00的时区偏移，长度为1~6个字符，URL编码为%2B08:00。 **默认取值**： 不涉及。

        :param zone_string: The zone_string of this ListFactorySupplementDataDayInstancesRequest.
        :type zone_string: str
        """
        self._zone_string = zone_string

    @property
    def status(self):
        r"""Gets the status of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 实例运行状态，用于筛选指定状态的作业实例。 **约束限制**： 不涉及。 **取值范围**： 长度为0~32个字符，取值如下： - waiting：等待运行。 - running：运行中。 - success：运行成功。 - fail：运行失败。 - running-exception：运行异常。 - pause：暂停。 - manual-stop：取消。 - freeze：冻结。 - skip-by-depend：跳过。 不传入该参数时查询所有状态。 **默认取值**： 不涉及。

        :return: The status of this ListFactorySupplementDataDayInstancesRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 实例运行状态，用于筛选指定状态的作业实例。 **约束限制**： 不涉及。 **取值范围**： 长度为0~32个字符，取值如下： - waiting：等待运行。 - running：运行中。 - success：运行成功。 - fail：运行失败。 - running-exception：运行异常。 - pause：暂停。 - manual-stop：取消。 - freeze：冻结。 - skip-by-depend：跳过。 不传入该参数时查询所有状态。 **默认取值**： 不涉及。

        :param status: The status of this ListFactorySupplementDataDayInstancesRequest.
        :type status: str
        """
        self._status = status

    @property
    def job_name(self):
        r"""Gets the job_name of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 作业名称，用于筛选指定作业的实例。 **约束限制**： 不涉及。 **取值范围**： 长度为0~128个字符。 **默认取值**： 不涉及。

        :return: The job_name of this ListFactorySupplementDataDayInstancesRequest.
        :rtype: str
        """
        return self._job_name

    @job_name.setter
    def job_name(self, job_name):
        r"""Sets the job_name of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 作业名称，用于筛选指定作业的实例。 **约束限制**： 不涉及。 **取值范围**： 长度为0~128个字符。 **默认取值**： 不涉及。

        :param job_name: The job_name of this ListFactorySupplementDataDayInstancesRequest.
        :type job_name: str
        """
        self._job_name = job_name

    @property
    def page(self):
        r"""Gets the page of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 分页列表的起始页，指定返回第几页的数据。 **约束限制**： 不涉及。 **取值范围**： 大于等于0的整数。 **默认取值**： 0。

        :return: The page of this ListFactorySupplementDataDayInstancesRequest.
        :rtype: int
        """
        return self._page

    @page.setter
    def page(self, page):
        r"""Sets the page of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 分页列表的起始页，指定返回第几页的数据。 **约束限制**： 不涉及。 **取值范围**： 大于等于0的整数。 **默认取值**： 0。

        :param page: The page of this ListFactorySupplementDataDayInstancesRequest.
        :type page: int
        """
        self._page = page

    @property
    def size(self):
        r"""Gets the size of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 分页返回结果，指定每页最大记录数。 **约束限制**： 不涉及。 **取值范围**： 1~1000的整数。 **默认取值**： 20。

        :return: The size of this ListFactorySupplementDataDayInstancesRequest.
        :rtype: int
        """
        return self._size

    @size.setter
    def size(self, size):
        r"""Sets the size of this ListFactorySupplementDataDayInstancesRequest.

        **参数解释**： 分页返回结果，指定每页最大记录数。 **约束限制**： 不涉及。 **取值范围**： 1~1000的整数。 **默认取值**： 20。

        :param size: The size of this ListFactorySupplementDataDayInstancesRequest.
        :type size: int
        """
        self._size = size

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
        if not isinstance(other, ListFactorySupplementDataDayInstancesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
