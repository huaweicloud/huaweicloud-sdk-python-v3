# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateDesktopPoolAttributesReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'description': 'str',
        'ou_name': 'str',
        'tags': 'list[Tag]',
        'disconnected_retention_period': 'int',
        'enable_autoscale': 'bool',
        'autoscale_policy': 'AutoscalePolicy',
        'user_reset_policy': 'UserResetPolicy',
        'in_maintenance_mode': 'bool',
        'desktop_name_policy_id': 'str',
        'availability_zone': 'str',
        'root_volume': 'DesktopPoolVolumeInfo',
        'data_volumes': 'list[DesktopPoolVolumeInfo]',
        'vpc_id': 'str',
        'subnet_ids': 'list[str]',
        'security_groups': 'list[SecurityGroupIdInfo]',
        'enterprise_project_id': 'str',
        'backup_vault_id': 'str'
    }

    attribute_map = {
        'name': 'name',
        'description': 'description',
        'ou_name': 'ou_name',
        'tags': 'tags',
        'disconnected_retention_period': 'disconnected_retention_period',
        'enable_autoscale': 'enable_autoscale',
        'autoscale_policy': 'autoscale_policy',
        'user_reset_policy': 'user_reset_policy',
        'in_maintenance_mode': 'in_maintenance_mode',
        'desktop_name_policy_id': 'desktop_name_policy_id',
        'availability_zone': 'availability_zone',
        'root_volume': 'root_volume',
        'data_volumes': 'data_volumes',
        'vpc_id': 'vpc_id',
        'subnet_ids': 'subnet_ids',
        'security_groups': 'security_groups',
        'enterprise_project_id': 'enterprise_project_id',
        'backup_vault_id': 'backup_vault_id'
    }

    def __init__(self, name=None, description=None, ou_name=None, tags=None, disconnected_retention_period=None, enable_autoscale=None, autoscale_policy=None, user_reset_policy=None, in_maintenance_mode=None, desktop_name_policy_id=None, availability_zone=None, root_volume=None, data_volumes=None, vpc_id=None, subnet_ids=None, security_groups=None, enterprise_project_id=None, backup_vault_id=None):
        r"""UpdateDesktopPoolAttributesReq

        The model defined in huaweicloud sdk

        :param name: 桌面池名称，桌面池名称必须保证唯一。桌面名称只允许输入中文、大写字母、小写字母、数字、中划线，长度范围为1~64。
        :type name: str
        :param description: 桌面池描述。
        :type description: str
        :param ou_name: OU名称，在对接AD时使用，需提前在AD中创建OU。
        :type ou_name: str
        :param tags: 标签列表。
        :type tags: list[:class:`huaweicloudsdkworkspace.v2.Tag`]
        :param disconnected_retention_period: 桌面断连多少分钟内，保留用户与桌面的绑定关系，超时后自动解绑。
        :type disconnected_retention_period: int
        :param enable_autoscale: 桌面池是否开启弹性伸缩类型，为false则表示不开启弹性伸缩，为true则表示开启弹性伸缩。
        :type enable_autoscale: bool
        :param autoscale_policy: 
        :type autoscale_policy: :class:`huaweicloudsdkworkspace.v2.AutoscalePolicy`
        :param user_reset_policy: 
        :type user_reset_policy: :class:`huaweicloudsdkworkspace.v2.UserResetPolicy`
        :param in_maintenance_mode: 是否处于管理员维护模式。
        :type in_maintenance_mode: bool
        :param desktop_name_policy_id: 策略id，用于指定生成桌面名称策略。
        :type desktop_name_policy_id: str
        :param availability_zone: 桌面池的可用区。
        :type availability_zone: str
        :param root_volume: 
        :type root_volume: :class:`huaweicloudsdkworkspace.v2.DesktopPoolVolumeInfo`
        :param data_volumes: 数据盘列表。
        :type data_volumes: list[:class:`huaweicloudsdkworkspace.v2.DesktopPoolVolumeInfo`]
        :param vpc_id: VPC ID
        :type vpc_id: str
        :param subnet_ids: 桌面池子网ID列表
        :type subnet_ids: list[str]
        :param security_groups: 桌面使用的安全组，如果不指定则默认使用桌面代理中指定的安全组
        :type security_groups: list[:class:`huaweicloudsdkworkspace.v2.SecurityGroupIdInfo`]
        :param enterprise_project_id: 企业项目ID
        :type enterprise_project_id: str
        :param backup_vault_id: CBR资源备份存储库ID，用于绑定备份云桌面。
        :type backup_vault_id: str
        """
        
        

        self._name = None
        self._description = None
        self._ou_name = None
        self._tags = None
        self._disconnected_retention_period = None
        self._enable_autoscale = None
        self._autoscale_policy = None
        self._user_reset_policy = None
        self._in_maintenance_mode = None
        self._desktop_name_policy_id = None
        self._availability_zone = None
        self._root_volume = None
        self._data_volumes = None
        self._vpc_id = None
        self._subnet_ids = None
        self._security_groups = None
        self._enterprise_project_id = None
        self._backup_vault_id = None
        self.discriminator = None

        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if ou_name is not None:
            self.ou_name = ou_name
        if tags is not None:
            self.tags = tags
        if disconnected_retention_period is not None:
            self.disconnected_retention_period = disconnected_retention_period
        if enable_autoscale is not None:
            self.enable_autoscale = enable_autoscale
        if autoscale_policy is not None:
            self.autoscale_policy = autoscale_policy
        if user_reset_policy is not None:
            self.user_reset_policy = user_reset_policy
        if in_maintenance_mode is not None:
            self.in_maintenance_mode = in_maintenance_mode
        if desktop_name_policy_id is not None:
            self.desktop_name_policy_id = desktop_name_policy_id
        if availability_zone is not None:
            self.availability_zone = availability_zone
        if root_volume is not None:
            self.root_volume = root_volume
        if data_volumes is not None:
            self.data_volumes = data_volumes
        if vpc_id is not None:
            self.vpc_id = vpc_id
        if subnet_ids is not None:
            self.subnet_ids = subnet_ids
        if security_groups is not None:
            self.security_groups = security_groups
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if backup_vault_id is not None:
            self.backup_vault_id = backup_vault_id

    @property
    def name(self):
        r"""Gets the name of this UpdateDesktopPoolAttributesReq.

        桌面池名称，桌面池名称必须保证唯一。桌面名称只允许输入中文、大写字母、小写字母、数字、中划线，长度范围为1~64。

        :return: The name of this UpdateDesktopPoolAttributesReq.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this UpdateDesktopPoolAttributesReq.

        桌面池名称，桌面池名称必须保证唯一。桌面名称只允许输入中文、大写字母、小写字母、数字、中划线，长度范围为1~64。

        :param name: The name of this UpdateDesktopPoolAttributesReq.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this UpdateDesktopPoolAttributesReq.

        桌面池描述。

        :return: The description of this UpdateDesktopPoolAttributesReq.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdateDesktopPoolAttributesReq.

        桌面池描述。

        :param description: The description of this UpdateDesktopPoolAttributesReq.
        :type description: str
        """
        self._description = description

    @property
    def ou_name(self):
        r"""Gets the ou_name of this UpdateDesktopPoolAttributesReq.

        OU名称，在对接AD时使用，需提前在AD中创建OU。

        :return: The ou_name of this UpdateDesktopPoolAttributesReq.
        :rtype: str
        """
        return self._ou_name

    @ou_name.setter
    def ou_name(self, ou_name):
        r"""Sets the ou_name of this UpdateDesktopPoolAttributesReq.

        OU名称，在对接AD时使用，需提前在AD中创建OU。

        :param ou_name: The ou_name of this UpdateDesktopPoolAttributesReq.
        :type ou_name: str
        """
        self._ou_name = ou_name

    @property
    def tags(self):
        r"""Gets the tags of this UpdateDesktopPoolAttributesReq.

        标签列表。

        :return: The tags of this UpdateDesktopPoolAttributesReq.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.Tag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this UpdateDesktopPoolAttributesReq.

        标签列表。

        :param tags: The tags of this UpdateDesktopPoolAttributesReq.
        :type tags: list[:class:`huaweicloudsdkworkspace.v2.Tag`]
        """
        self._tags = tags

    @property
    def disconnected_retention_period(self):
        r"""Gets the disconnected_retention_period of this UpdateDesktopPoolAttributesReq.

        桌面断连多少分钟内，保留用户与桌面的绑定关系，超时后自动解绑。

        :return: The disconnected_retention_period of this UpdateDesktopPoolAttributesReq.
        :rtype: int
        """
        return self._disconnected_retention_period

    @disconnected_retention_period.setter
    def disconnected_retention_period(self, disconnected_retention_period):
        r"""Sets the disconnected_retention_period of this UpdateDesktopPoolAttributesReq.

        桌面断连多少分钟内，保留用户与桌面的绑定关系，超时后自动解绑。

        :param disconnected_retention_period: The disconnected_retention_period of this UpdateDesktopPoolAttributesReq.
        :type disconnected_retention_period: int
        """
        self._disconnected_retention_period = disconnected_retention_period

    @property
    def enable_autoscale(self):
        r"""Gets the enable_autoscale of this UpdateDesktopPoolAttributesReq.

        桌面池是否开启弹性伸缩类型，为false则表示不开启弹性伸缩，为true则表示开启弹性伸缩。

        :return: The enable_autoscale of this UpdateDesktopPoolAttributesReq.
        :rtype: bool
        """
        return self._enable_autoscale

    @enable_autoscale.setter
    def enable_autoscale(self, enable_autoscale):
        r"""Sets the enable_autoscale of this UpdateDesktopPoolAttributesReq.

        桌面池是否开启弹性伸缩类型，为false则表示不开启弹性伸缩，为true则表示开启弹性伸缩。

        :param enable_autoscale: The enable_autoscale of this UpdateDesktopPoolAttributesReq.
        :type enable_autoscale: bool
        """
        self._enable_autoscale = enable_autoscale

    @property
    def autoscale_policy(self):
        r"""Gets the autoscale_policy of this UpdateDesktopPoolAttributesReq.

        :return: The autoscale_policy of this UpdateDesktopPoolAttributesReq.
        :rtype: :class:`huaweicloudsdkworkspace.v2.AutoscalePolicy`
        """
        return self._autoscale_policy

    @autoscale_policy.setter
    def autoscale_policy(self, autoscale_policy):
        r"""Sets the autoscale_policy of this UpdateDesktopPoolAttributesReq.

        :param autoscale_policy: The autoscale_policy of this UpdateDesktopPoolAttributesReq.
        :type autoscale_policy: :class:`huaweicloudsdkworkspace.v2.AutoscalePolicy`
        """
        self._autoscale_policy = autoscale_policy

    @property
    def user_reset_policy(self):
        r"""Gets the user_reset_policy of this UpdateDesktopPoolAttributesReq.

        :return: The user_reset_policy of this UpdateDesktopPoolAttributesReq.
        :rtype: :class:`huaweicloudsdkworkspace.v2.UserResetPolicy`
        """
        return self._user_reset_policy

    @user_reset_policy.setter
    def user_reset_policy(self, user_reset_policy):
        r"""Sets the user_reset_policy of this UpdateDesktopPoolAttributesReq.

        :param user_reset_policy: The user_reset_policy of this UpdateDesktopPoolAttributesReq.
        :type user_reset_policy: :class:`huaweicloudsdkworkspace.v2.UserResetPolicy`
        """
        self._user_reset_policy = user_reset_policy

    @property
    def in_maintenance_mode(self):
        r"""Gets the in_maintenance_mode of this UpdateDesktopPoolAttributesReq.

        是否处于管理员维护模式。

        :return: The in_maintenance_mode of this UpdateDesktopPoolAttributesReq.
        :rtype: bool
        """
        return self._in_maintenance_mode

    @in_maintenance_mode.setter
    def in_maintenance_mode(self, in_maintenance_mode):
        r"""Sets the in_maintenance_mode of this UpdateDesktopPoolAttributesReq.

        是否处于管理员维护模式。

        :param in_maintenance_mode: The in_maintenance_mode of this UpdateDesktopPoolAttributesReq.
        :type in_maintenance_mode: bool
        """
        self._in_maintenance_mode = in_maintenance_mode

    @property
    def desktop_name_policy_id(self):
        r"""Gets the desktop_name_policy_id of this UpdateDesktopPoolAttributesReq.

        策略id，用于指定生成桌面名称策略。

        :return: The desktop_name_policy_id of this UpdateDesktopPoolAttributesReq.
        :rtype: str
        """
        return self._desktop_name_policy_id

    @desktop_name_policy_id.setter
    def desktop_name_policy_id(self, desktop_name_policy_id):
        r"""Sets the desktop_name_policy_id of this UpdateDesktopPoolAttributesReq.

        策略id，用于指定生成桌面名称策略。

        :param desktop_name_policy_id: The desktop_name_policy_id of this UpdateDesktopPoolAttributesReq.
        :type desktop_name_policy_id: str
        """
        self._desktop_name_policy_id = desktop_name_policy_id

    @property
    def availability_zone(self):
        r"""Gets the availability_zone of this UpdateDesktopPoolAttributesReq.

        桌面池的可用区。

        :return: The availability_zone of this UpdateDesktopPoolAttributesReq.
        :rtype: str
        """
        return self._availability_zone

    @availability_zone.setter
    def availability_zone(self, availability_zone):
        r"""Sets the availability_zone of this UpdateDesktopPoolAttributesReq.

        桌面池的可用区。

        :param availability_zone: The availability_zone of this UpdateDesktopPoolAttributesReq.
        :type availability_zone: str
        """
        self._availability_zone = availability_zone

    @property
    def root_volume(self):
        r"""Gets the root_volume of this UpdateDesktopPoolAttributesReq.

        :return: The root_volume of this UpdateDesktopPoolAttributesReq.
        :rtype: :class:`huaweicloudsdkworkspace.v2.DesktopPoolVolumeInfo`
        """
        return self._root_volume

    @root_volume.setter
    def root_volume(self, root_volume):
        r"""Sets the root_volume of this UpdateDesktopPoolAttributesReq.

        :param root_volume: The root_volume of this UpdateDesktopPoolAttributesReq.
        :type root_volume: :class:`huaweicloudsdkworkspace.v2.DesktopPoolVolumeInfo`
        """
        self._root_volume = root_volume

    @property
    def data_volumes(self):
        r"""Gets the data_volumes of this UpdateDesktopPoolAttributesReq.

        数据盘列表。

        :return: The data_volumes of this UpdateDesktopPoolAttributesReq.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.DesktopPoolVolumeInfo`]
        """
        return self._data_volumes

    @data_volumes.setter
    def data_volumes(self, data_volumes):
        r"""Sets the data_volumes of this UpdateDesktopPoolAttributesReq.

        数据盘列表。

        :param data_volumes: The data_volumes of this UpdateDesktopPoolAttributesReq.
        :type data_volumes: list[:class:`huaweicloudsdkworkspace.v2.DesktopPoolVolumeInfo`]
        """
        self._data_volumes = data_volumes

    @property
    def vpc_id(self):
        r"""Gets the vpc_id of this UpdateDesktopPoolAttributesReq.

        VPC ID

        :return: The vpc_id of this UpdateDesktopPoolAttributesReq.
        :rtype: str
        """
        return self._vpc_id

    @vpc_id.setter
    def vpc_id(self, vpc_id):
        r"""Sets the vpc_id of this UpdateDesktopPoolAttributesReq.

        VPC ID

        :param vpc_id: The vpc_id of this UpdateDesktopPoolAttributesReq.
        :type vpc_id: str
        """
        self._vpc_id = vpc_id

    @property
    def subnet_ids(self):
        r"""Gets the subnet_ids of this UpdateDesktopPoolAttributesReq.

        桌面池子网ID列表

        :return: The subnet_ids of this UpdateDesktopPoolAttributesReq.
        :rtype: list[str]
        """
        return self._subnet_ids

    @subnet_ids.setter
    def subnet_ids(self, subnet_ids):
        r"""Sets the subnet_ids of this UpdateDesktopPoolAttributesReq.

        桌面池子网ID列表

        :param subnet_ids: The subnet_ids of this UpdateDesktopPoolAttributesReq.
        :type subnet_ids: list[str]
        """
        self._subnet_ids = subnet_ids

    @property
    def security_groups(self):
        r"""Gets the security_groups of this UpdateDesktopPoolAttributesReq.

        桌面使用的安全组，如果不指定则默认使用桌面代理中指定的安全组

        :return: The security_groups of this UpdateDesktopPoolAttributesReq.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.SecurityGroupIdInfo`]
        """
        return self._security_groups

    @security_groups.setter
    def security_groups(self, security_groups):
        r"""Sets the security_groups of this UpdateDesktopPoolAttributesReq.

        桌面使用的安全组，如果不指定则默认使用桌面代理中指定的安全组

        :param security_groups: The security_groups of this UpdateDesktopPoolAttributesReq.
        :type security_groups: list[:class:`huaweicloudsdkworkspace.v2.SecurityGroupIdInfo`]
        """
        self._security_groups = security_groups

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this UpdateDesktopPoolAttributesReq.

        企业项目ID

        :return: The enterprise_project_id of this UpdateDesktopPoolAttributesReq.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this UpdateDesktopPoolAttributesReq.

        企业项目ID

        :param enterprise_project_id: The enterprise_project_id of this UpdateDesktopPoolAttributesReq.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def backup_vault_id(self):
        r"""Gets the backup_vault_id of this UpdateDesktopPoolAttributesReq.

        CBR资源备份存储库ID，用于绑定备份云桌面。

        :return: The backup_vault_id of this UpdateDesktopPoolAttributesReq.
        :rtype: str
        """
        return self._backup_vault_id

    @backup_vault_id.setter
    def backup_vault_id(self, backup_vault_id):
        r"""Sets the backup_vault_id of this UpdateDesktopPoolAttributesReq.

        CBR资源备份存储库ID，用于绑定备份云桌面。

        :param backup_vault_id: The backup_vault_id of this UpdateDesktopPoolAttributesReq.
        :type backup_vault_id: str
        """
        self._backup_vault_id = backup_vault_id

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
        if not isinstance(other, UpdateDesktopPoolAttributesReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
