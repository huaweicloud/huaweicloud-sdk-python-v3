# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateDesktopReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'desktop_type': 'str',
        'availability_zone': 'str',
        'product_id': 'str',
        'buy_type': 'str',
        'image_type': 'str',
        'image_id': 'str',
        'root_volume': 'Volume',
        'data_volumes': 'list[Volume]',
        'nics': 'list[Nic]',
        'security_groups': 'list[SecurityGroupIdInfo]',
        'desktops': 'list[Desktop]',
        'desktop_name': 'str',
        'desktop_ips': 'list[str]',
        'size': 'int',
        'email_notification': 'bool',
        'disable_scheduled_stop_vm': 'bool',
        'enterprise_project_id': 'str',
        'backup_vault_id': 'str',
        'backup_id': 'str',
        'ou_name': 'str',
        'tags': 'list[Tag]',
        'apply_shared_vpc_dedicated_param': 'ApplySharedVpcDedicatedParam',
        'eip': 'Eip',
        'desktop_name_policy_id': 'str',
        'hour_package_product_id': 'str',
        'hour_package_offering_id': 'str',
        'if_mount_old_desktop_disk': 'bool',
        'domain': 'str'
    }

    attribute_map = {
        'desktop_type': 'desktop_type',
        'availability_zone': 'availability_zone',
        'product_id': 'product_id',
        'buy_type': 'buy_type',
        'image_type': 'image_type',
        'image_id': 'image_id',
        'root_volume': 'root_volume',
        'data_volumes': 'data_volumes',
        'nics': 'nics',
        'security_groups': 'security_groups',
        'desktops': 'desktops',
        'desktop_name': 'desktop_name',
        'desktop_ips': 'desktop_ips',
        'size': 'size',
        'email_notification': 'email_notification',
        'disable_scheduled_stop_vm': 'disable_scheduled_stop_vm',
        'enterprise_project_id': 'enterprise_project_id',
        'backup_vault_id': 'backup_vault_id',
        'backup_id': 'backup_id',
        'ou_name': 'ou_name',
        'tags': 'tags',
        'apply_shared_vpc_dedicated_param': 'apply_shared_vpc_dedicated_param',
        'eip': 'eip',
        'desktop_name_policy_id': 'desktop_name_policy_id',
        'hour_package_product_id': 'hour_package_product_id',
        'hour_package_offering_id': 'hour_package_offering_id',
        'if_mount_old_desktop_disk': 'if_mount_old_desktop_disk',
        'domain': 'domain'
    }

    def __init__(self, desktop_type=None, availability_zone=None, product_id=None, buy_type=None, image_type=None, image_id=None, root_volume=None, data_volumes=None, nics=None, security_groups=None, desktops=None, desktop_name=None, desktop_ips=None, size=None, email_notification=None, disable_scheduled_stop_vm=None, enterprise_project_id=None, backup_vault_id=None, backup_id=None, ou_name=None, tags=None, apply_shared_vpc_dedicated_param=None, eip=None, desktop_name_policy_id=None, hour_package_product_id=None, hour_package_offering_id=None, if_mount_old_desktop_disk=None, domain=None):
        r"""CreateDesktopReq

        The model defined in huaweicloud sdk

        :param desktop_type: 云桌面类型。 - DEDICATED：专属桌面，单用户。 - SHARED: 多用户共享桌面。
        :type desktop_type: str
        :param availability_zone: 可用分区。将桌面创建到指定的可用分区。
        :type availability_zone: str
        :param product_id: 套餐ID。
        :type product_id: str
        :param buy_type: console页面购买方式。默认值为custom。  - speed：快速购买。 - custom：自定义购买。
        :type buy_type: str
        :param image_type: 镜像类型。默认值为private。  - private：私有镜像。 - gold：公共镜像。
        :type image_type: str
        :param image_id: 镜像ID，用于私有镜像创建桌面场景，配合product_id使用。创建桌面时必传。
        :type image_id: str
        :param root_volume: 
        :type root_volume: :class:`huaweicloudsdkworkspace.v2.Volume`
        :param data_volumes: 数据盘列表。
        :type data_volumes: list[:class:`huaweicloudsdkworkspace.v2.Volume`]
        :param nics: 桌面对应的网卡信息，如果不指定则使用默认网卡。
        :type nics: list[:class:`huaweicloudsdkworkspace.v2.Nic`]
        :param security_groups: 桌面使用的安全组，如果不指定则默认使用桌面代理中指定的安全组。
        :type security_groups: list[:class:`huaweicloudsdkworkspace.v2.SecurityGroupIdInfo`]
        :param desktops: 创建桌面使用的参数列表。长度为1-100。
        :type desktops: list[:class:`huaweicloudsdkworkspace.v2.Desktop`]
        :param desktop_name: 搭配size使用，当size为1时代表桌面名，位数1-15，当size大于1时代表桌面名前缀，位数：1-13。
        :type desktop_name: str
        :param desktop_ips: 桌面指定分配的ip地址列表,最小为0，最大为100。
        :type desktop_ips: list[str]
        :param size: 创建不分配用户的桌面的个数，和desktops不能同时生效，搭配desktop_name使用。
        :type size: int
        :param email_notification: 创建成功后是否发送邮件通知桌面用户，默认为true。
        :type email_notification: bool
        :param disable_scheduled_stop_vm: 是否禁用20分钟自动关机定时任务。当创建不分配用户的桌面时，默认会创建20分钟后自动关机的定时任务。 设置为true时跳过该定时任务创建。默认为false。
        :type disable_scheduled_stop_vm: bool
        :param enterprise_project_id: 企业项目ID，默认\&quot;0。\&quot;
        :type enterprise_project_id: str
        :param backup_vault_id: CBR资源备份存储库ID，用于绑定备份云桌面。
        :type backup_vault_id: str
        :param backup_id: CBR资源备份ID，基于备份恢复云桌面。
        :type backup_id: str
        :param ou_name: OU名称，在对接AD时使用，需提前在AD中创建OU。
        :type ou_name: str
        :param tags: 标签列表。
        :type tags: list[:class:`huaweicloudsdkworkspace.v2.Tag`]
        :param apply_shared_vpc_dedicated_param: 
        :type apply_shared_vpc_dedicated_param: :class:`huaweicloudsdkworkspace.v2.ApplySharedVpcDedicatedParam`
        :param eip: 
        :type eip: :class:`huaweicloudsdkworkspace.v2.Eip`
        :param desktop_name_policy_id: 策略id，用于指定生成桌面名称策略，如果指定了桌面名称则优先使用指定的桌面名称。
        :type desktop_name_policy_id: str
        :param hour_package_product_id: 桌面小时包套餐ID。
        :type hour_package_product_id: str
        :param hour_package_offering_id: 桌面小时包offeringID。
        :type hour_package_offering_id: str
        :param if_mount_old_desktop_disk: 是否在发放新桌面时，挂载旧桌面磁盘为数据盘
        :type if_mount_old_desktop_disk: bool
        :param domain: 桌面分配的域。
        :type domain: str
        """
        
        

        self._desktop_type = None
        self._availability_zone = None
        self._product_id = None
        self._buy_type = None
        self._image_type = None
        self._image_id = None
        self._root_volume = None
        self._data_volumes = None
        self._nics = None
        self._security_groups = None
        self._desktops = None
        self._desktop_name = None
        self._desktop_ips = None
        self._size = None
        self._email_notification = None
        self._disable_scheduled_stop_vm = None
        self._enterprise_project_id = None
        self._backup_vault_id = None
        self._backup_id = None
        self._ou_name = None
        self._tags = None
        self._apply_shared_vpc_dedicated_param = None
        self._eip = None
        self._desktop_name_policy_id = None
        self._hour_package_product_id = None
        self._hour_package_offering_id = None
        self._if_mount_old_desktop_disk = None
        self._domain = None
        self.discriminator = None

        self.desktop_type = desktop_type
        if availability_zone is not None:
            self.availability_zone = availability_zone
        self.product_id = product_id
        if buy_type is not None:
            self.buy_type = buy_type
        if image_type is not None:
            self.image_type = image_type
        if image_id is not None:
            self.image_id = image_id
        self.root_volume = root_volume
        if data_volumes is not None:
            self.data_volumes = data_volumes
        if nics is not None:
            self.nics = nics
        if security_groups is not None:
            self.security_groups = security_groups
        if desktops is not None:
            self.desktops = desktops
        if desktop_name is not None:
            self.desktop_name = desktop_name
        if desktop_ips is not None:
            self.desktop_ips = desktop_ips
        if size is not None:
            self.size = size
        if email_notification is not None:
            self.email_notification = email_notification
        if disable_scheduled_stop_vm is not None:
            self.disable_scheduled_stop_vm = disable_scheduled_stop_vm
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if backup_vault_id is not None:
            self.backup_vault_id = backup_vault_id
        if backup_id is not None:
            self.backup_id = backup_id
        if ou_name is not None:
            self.ou_name = ou_name
        if tags is not None:
            self.tags = tags
        if apply_shared_vpc_dedicated_param is not None:
            self.apply_shared_vpc_dedicated_param = apply_shared_vpc_dedicated_param
        if eip is not None:
            self.eip = eip
        if desktop_name_policy_id is not None:
            self.desktop_name_policy_id = desktop_name_policy_id
        if hour_package_product_id is not None:
            self.hour_package_product_id = hour_package_product_id
        if hour_package_offering_id is not None:
            self.hour_package_offering_id = hour_package_offering_id
        if if_mount_old_desktop_disk is not None:
            self.if_mount_old_desktop_disk = if_mount_old_desktop_disk
        if domain is not None:
            self.domain = domain

    @property
    def desktop_type(self):
        r"""Gets the desktop_type of this CreateDesktopReq.

        云桌面类型。 - DEDICATED：专属桌面，单用户。 - SHARED: 多用户共享桌面。

        :return: The desktop_type of this CreateDesktopReq.
        :rtype: str
        """
        return self._desktop_type

    @desktop_type.setter
    def desktop_type(self, desktop_type):
        r"""Sets the desktop_type of this CreateDesktopReq.

        云桌面类型。 - DEDICATED：专属桌面，单用户。 - SHARED: 多用户共享桌面。

        :param desktop_type: The desktop_type of this CreateDesktopReq.
        :type desktop_type: str
        """
        self._desktop_type = desktop_type

    @property
    def availability_zone(self):
        r"""Gets the availability_zone of this CreateDesktopReq.

        可用分区。将桌面创建到指定的可用分区。

        :return: The availability_zone of this CreateDesktopReq.
        :rtype: str
        """
        return self._availability_zone

    @availability_zone.setter
    def availability_zone(self, availability_zone):
        r"""Sets the availability_zone of this CreateDesktopReq.

        可用分区。将桌面创建到指定的可用分区。

        :param availability_zone: The availability_zone of this CreateDesktopReq.
        :type availability_zone: str
        """
        self._availability_zone = availability_zone

    @property
    def product_id(self):
        r"""Gets the product_id of this CreateDesktopReq.

        套餐ID。

        :return: The product_id of this CreateDesktopReq.
        :rtype: str
        """
        return self._product_id

    @product_id.setter
    def product_id(self, product_id):
        r"""Sets the product_id of this CreateDesktopReq.

        套餐ID。

        :param product_id: The product_id of this CreateDesktopReq.
        :type product_id: str
        """
        self._product_id = product_id

    @property
    def buy_type(self):
        r"""Gets the buy_type of this CreateDesktopReq.

        console页面购买方式。默认值为custom。  - speed：快速购买。 - custom：自定义购买。

        :return: The buy_type of this CreateDesktopReq.
        :rtype: str
        """
        return self._buy_type

    @buy_type.setter
    def buy_type(self, buy_type):
        r"""Sets the buy_type of this CreateDesktopReq.

        console页面购买方式。默认值为custom。  - speed：快速购买。 - custom：自定义购买。

        :param buy_type: The buy_type of this CreateDesktopReq.
        :type buy_type: str
        """
        self._buy_type = buy_type

    @property
    def image_type(self):
        r"""Gets the image_type of this CreateDesktopReq.

        镜像类型。默认值为private。  - private：私有镜像。 - gold：公共镜像。

        :return: The image_type of this CreateDesktopReq.
        :rtype: str
        """
        return self._image_type

    @image_type.setter
    def image_type(self, image_type):
        r"""Sets the image_type of this CreateDesktopReq.

        镜像类型。默认值为private。  - private：私有镜像。 - gold：公共镜像。

        :param image_type: The image_type of this CreateDesktopReq.
        :type image_type: str
        """
        self._image_type = image_type

    @property
    def image_id(self):
        r"""Gets the image_id of this CreateDesktopReq.

        镜像ID，用于私有镜像创建桌面场景，配合product_id使用。创建桌面时必传。

        :return: The image_id of this CreateDesktopReq.
        :rtype: str
        """
        return self._image_id

    @image_id.setter
    def image_id(self, image_id):
        r"""Sets the image_id of this CreateDesktopReq.

        镜像ID，用于私有镜像创建桌面场景，配合product_id使用。创建桌面时必传。

        :param image_id: The image_id of this CreateDesktopReq.
        :type image_id: str
        """
        self._image_id = image_id

    @property
    def root_volume(self):
        r"""Gets the root_volume of this CreateDesktopReq.

        :return: The root_volume of this CreateDesktopReq.
        :rtype: :class:`huaweicloudsdkworkspace.v2.Volume`
        """
        return self._root_volume

    @root_volume.setter
    def root_volume(self, root_volume):
        r"""Sets the root_volume of this CreateDesktopReq.

        :param root_volume: The root_volume of this CreateDesktopReq.
        :type root_volume: :class:`huaweicloudsdkworkspace.v2.Volume`
        """
        self._root_volume = root_volume

    @property
    def data_volumes(self):
        r"""Gets the data_volumes of this CreateDesktopReq.

        数据盘列表。

        :return: The data_volumes of this CreateDesktopReq.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.Volume`]
        """
        return self._data_volumes

    @data_volumes.setter
    def data_volumes(self, data_volumes):
        r"""Sets the data_volumes of this CreateDesktopReq.

        数据盘列表。

        :param data_volumes: The data_volumes of this CreateDesktopReq.
        :type data_volumes: list[:class:`huaweicloudsdkworkspace.v2.Volume`]
        """
        self._data_volumes = data_volumes

    @property
    def nics(self):
        r"""Gets the nics of this CreateDesktopReq.

        桌面对应的网卡信息，如果不指定则使用默认网卡。

        :return: The nics of this CreateDesktopReq.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.Nic`]
        """
        return self._nics

    @nics.setter
    def nics(self, nics):
        r"""Sets the nics of this CreateDesktopReq.

        桌面对应的网卡信息，如果不指定则使用默认网卡。

        :param nics: The nics of this CreateDesktopReq.
        :type nics: list[:class:`huaweicloudsdkworkspace.v2.Nic`]
        """
        self._nics = nics

    @property
    def security_groups(self):
        r"""Gets the security_groups of this CreateDesktopReq.

        桌面使用的安全组，如果不指定则默认使用桌面代理中指定的安全组。

        :return: The security_groups of this CreateDesktopReq.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.SecurityGroupIdInfo`]
        """
        return self._security_groups

    @security_groups.setter
    def security_groups(self, security_groups):
        r"""Sets the security_groups of this CreateDesktopReq.

        桌面使用的安全组，如果不指定则默认使用桌面代理中指定的安全组。

        :param security_groups: The security_groups of this CreateDesktopReq.
        :type security_groups: list[:class:`huaweicloudsdkworkspace.v2.SecurityGroupIdInfo`]
        """
        self._security_groups = security_groups

    @property
    def desktops(self):
        r"""Gets the desktops of this CreateDesktopReq.

        创建桌面使用的参数列表。长度为1-100。

        :return: The desktops of this CreateDesktopReq.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.Desktop`]
        """
        return self._desktops

    @desktops.setter
    def desktops(self, desktops):
        r"""Sets the desktops of this CreateDesktopReq.

        创建桌面使用的参数列表。长度为1-100。

        :param desktops: The desktops of this CreateDesktopReq.
        :type desktops: list[:class:`huaweicloudsdkworkspace.v2.Desktop`]
        """
        self._desktops = desktops

    @property
    def desktop_name(self):
        r"""Gets the desktop_name of this CreateDesktopReq.

        搭配size使用，当size为1时代表桌面名，位数1-15，当size大于1时代表桌面名前缀，位数：1-13。

        :return: The desktop_name of this CreateDesktopReq.
        :rtype: str
        """
        return self._desktop_name

    @desktop_name.setter
    def desktop_name(self, desktop_name):
        r"""Sets the desktop_name of this CreateDesktopReq.

        搭配size使用，当size为1时代表桌面名，位数1-15，当size大于1时代表桌面名前缀，位数：1-13。

        :param desktop_name: The desktop_name of this CreateDesktopReq.
        :type desktop_name: str
        """
        self._desktop_name = desktop_name

    @property
    def desktop_ips(self):
        r"""Gets the desktop_ips of this CreateDesktopReq.

        桌面指定分配的ip地址列表,最小为0，最大为100。

        :return: The desktop_ips of this CreateDesktopReq.
        :rtype: list[str]
        """
        return self._desktop_ips

    @desktop_ips.setter
    def desktop_ips(self, desktop_ips):
        r"""Sets the desktop_ips of this CreateDesktopReq.

        桌面指定分配的ip地址列表,最小为0，最大为100。

        :param desktop_ips: The desktop_ips of this CreateDesktopReq.
        :type desktop_ips: list[str]
        """
        self._desktop_ips = desktop_ips

    @property
    def size(self):
        r"""Gets the size of this CreateDesktopReq.

        创建不分配用户的桌面的个数，和desktops不能同时生效，搭配desktop_name使用。

        :return: The size of this CreateDesktopReq.
        :rtype: int
        """
        return self._size

    @size.setter
    def size(self, size):
        r"""Sets the size of this CreateDesktopReq.

        创建不分配用户的桌面的个数，和desktops不能同时生效，搭配desktop_name使用。

        :param size: The size of this CreateDesktopReq.
        :type size: int
        """
        self._size = size

    @property
    def email_notification(self):
        r"""Gets the email_notification of this CreateDesktopReq.

        创建成功后是否发送邮件通知桌面用户，默认为true。

        :return: The email_notification of this CreateDesktopReq.
        :rtype: bool
        """
        return self._email_notification

    @email_notification.setter
    def email_notification(self, email_notification):
        r"""Sets the email_notification of this CreateDesktopReq.

        创建成功后是否发送邮件通知桌面用户，默认为true。

        :param email_notification: The email_notification of this CreateDesktopReq.
        :type email_notification: bool
        """
        self._email_notification = email_notification

    @property
    def disable_scheduled_stop_vm(self):
        r"""Gets the disable_scheduled_stop_vm of this CreateDesktopReq.

        是否禁用20分钟自动关机定时任务。当创建不分配用户的桌面时，默认会创建20分钟后自动关机的定时任务。 设置为true时跳过该定时任务创建。默认为false。

        :return: The disable_scheduled_stop_vm of this CreateDesktopReq.
        :rtype: bool
        """
        return self._disable_scheduled_stop_vm

    @disable_scheduled_stop_vm.setter
    def disable_scheduled_stop_vm(self, disable_scheduled_stop_vm):
        r"""Sets the disable_scheduled_stop_vm of this CreateDesktopReq.

        是否禁用20分钟自动关机定时任务。当创建不分配用户的桌面时，默认会创建20分钟后自动关机的定时任务。 设置为true时跳过该定时任务创建。默认为false。

        :param disable_scheduled_stop_vm: The disable_scheduled_stop_vm of this CreateDesktopReq.
        :type disable_scheduled_stop_vm: bool
        """
        self._disable_scheduled_stop_vm = disable_scheduled_stop_vm

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this CreateDesktopReq.

        企业项目ID，默认\"0。\"

        :return: The enterprise_project_id of this CreateDesktopReq.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this CreateDesktopReq.

        企业项目ID，默认\"0。\"

        :param enterprise_project_id: The enterprise_project_id of this CreateDesktopReq.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def backup_vault_id(self):
        r"""Gets the backup_vault_id of this CreateDesktopReq.

        CBR资源备份存储库ID，用于绑定备份云桌面。

        :return: The backup_vault_id of this CreateDesktopReq.
        :rtype: str
        """
        return self._backup_vault_id

    @backup_vault_id.setter
    def backup_vault_id(self, backup_vault_id):
        r"""Sets the backup_vault_id of this CreateDesktopReq.

        CBR资源备份存储库ID，用于绑定备份云桌面。

        :param backup_vault_id: The backup_vault_id of this CreateDesktopReq.
        :type backup_vault_id: str
        """
        self._backup_vault_id = backup_vault_id

    @property
    def backup_id(self):
        r"""Gets the backup_id of this CreateDesktopReq.

        CBR资源备份ID，基于备份恢复云桌面。

        :return: The backup_id of this CreateDesktopReq.
        :rtype: str
        """
        return self._backup_id

    @backup_id.setter
    def backup_id(self, backup_id):
        r"""Sets the backup_id of this CreateDesktopReq.

        CBR资源备份ID，基于备份恢复云桌面。

        :param backup_id: The backup_id of this CreateDesktopReq.
        :type backup_id: str
        """
        self._backup_id = backup_id

    @property
    def ou_name(self):
        r"""Gets the ou_name of this CreateDesktopReq.

        OU名称，在对接AD时使用，需提前在AD中创建OU。

        :return: The ou_name of this CreateDesktopReq.
        :rtype: str
        """
        return self._ou_name

    @ou_name.setter
    def ou_name(self, ou_name):
        r"""Sets the ou_name of this CreateDesktopReq.

        OU名称，在对接AD时使用，需提前在AD中创建OU。

        :param ou_name: The ou_name of this CreateDesktopReq.
        :type ou_name: str
        """
        self._ou_name = ou_name

    @property
    def tags(self):
        r"""Gets the tags of this CreateDesktopReq.

        标签列表。

        :return: The tags of this CreateDesktopReq.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.Tag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CreateDesktopReq.

        标签列表。

        :param tags: The tags of this CreateDesktopReq.
        :type tags: list[:class:`huaweicloudsdkworkspace.v2.Tag`]
        """
        self._tags = tags

    @property
    def apply_shared_vpc_dedicated_param(self):
        r"""Gets the apply_shared_vpc_dedicated_param of this CreateDesktopReq.

        :return: The apply_shared_vpc_dedicated_param of this CreateDesktopReq.
        :rtype: :class:`huaweicloudsdkworkspace.v2.ApplySharedVpcDedicatedParam`
        """
        return self._apply_shared_vpc_dedicated_param

    @apply_shared_vpc_dedicated_param.setter
    def apply_shared_vpc_dedicated_param(self, apply_shared_vpc_dedicated_param):
        r"""Sets the apply_shared_vpc_dedicated_param of this CreateDesktopReq.

        :param apply_shared_vpc_dedicated_param: The apply_shared_vpc_dedicated_param of this CreateDesktopReq.
        :type apply_shared_vpc_dedicated_param: :class:`huaweicloudsdkworkspace.v2.ApplySharedVpcDedicatedParam`
        """
        self._apply_shared_vpc_dedicated_param = apply_shared_vpc_dedicated_param

    @property
    def eip(self):
        r"""Gets the eip of this CreateDesktopReq.

        :return: The eip of this CreateDesktopReq.
        :rtype: :class:`huaweicloudsdkworkspace.v2.Eip`
        """
        return self._eip

    @eip.setter
    def eip(self, eip):
        r"""Sets the eip of this CreateDesktopReq.

        :param eip: The eip of this CreateDesktopReq.
        :type eip: :class:`huaweicloudsdkworkspace.v2.Eip`
        """
        self._eip = eip

    @property
    def desktop_name_policy_id(self):
        r"""Gets the desktop_name_policy_id of this CreateDesktopReq.

        策略id，用于指定生成桌面名称策略，如果指定了桌面名称则优先使用指定的桌面名称。

        :return: The desktop_name_policy_id of this CreateDesktopReq.
        :rtype: str
        """
        return self._desktop_name_policy_id

    @desktop_name_policy_id.setter
    def desktop_name_policy_id(self, desktop_name_policy_id):
        r"""Sets the desktop_name_policy_id of this CreateDesktopReq.

        策略id，用于指定生成桌面名称策略，如果指定了桌面名称则优先使用指定的桌面名称。

        :param desktop_name_policy_id: The desktop_name_policy_id of this CreateDesktopReq.
        :type desktop_name_policy_id: str
        """
        self._desktop_name_policy_id = desktop_name_policy_id

    @property
    def hour_package_product_id(self):
        r"""Gets the hour_package_product_id of this CreateDesktopReq.

        桌面小时包套餐ID。

        :return: The hour_package_product_id of this CreateDesktopReq.
        :rtype: str
        """
        return self._hour_package_product_id

    @hour_package_product_id.setter
    def hour_package_product_id(self, hour_package_product_id):
        r"""Sets the hour_package_product_id of this CreateDesktopReq.

        桌面小时包套餐ID。

        :param hour_package_product_id: The hour_package_product_id of this CreateDesktopReq.
        :type hour_package_product_id: str
        """
        self._hour_package_product_id = hour_package_product_id

    @property
    def hour_package_offering_id(self):
        r"""Gets the hour_package_offering_id of this CreateDesktopReq.

        桌面小时包offeringID。

        :return: The hour_package_offering_id of this CreateDesktopReq.
        :rtype: str
        """
        return self._hour_package_offering_id

    @hour_package_offering_id.setter
    def hour_package_offering_id(self, hour_package_offering_id):
        r"""Sets the hour_package_offering_id of this CreateDesktopReq.

        桌面小时包offeringID。

        :param hour_package_offering_id: The hour_package_offering_id of this CreateDesktopReq.
        :type hour_package_offering_id: str
        """
        self._hour_package_offering_id = hour_package_offering_id

    @property
    def if_mount_old_desktop_disk(self):
        r"""Gets the if_mount_old_desktop_disk of this CreateDesktopReq.

        是否在发放新桌面时，挂载旧桌面磁盘为数据盘

        :return: The if_mount_old_desktop_disk of this CreateDesktopReq.
        :rtype: bool
        """
        return self._if_mount_old_desktop_disk

    @if_mount_old_desktop_disk.setter
    def if_mount_old_desktop_disk(self, if_mount_old_desktop_disk):
        r"""Sets the if_mount_old_desktop_disk of this CreateDesktopReq.

        是否在发放新桌面时，挂载旧桌面磁盘为数据盘

        :param if_mount_old_desktop_disk: The if_mount_old_desktop_disk of this CreateDesktopReq.
        :type if_mount_old_desktop_disk: bool
        """
        self._if_mount_old_desktop_disk = if_mount_old_desktop_disk

    @property
    def domain(self):
        r"""Gets the domain of this CreateDesktopReq.

        桌面分配的域。

        :return: The domain of this CreateDesktopReq.
        :rtype: str
        """
        return self._domain

    @domain.setter
    def domain(self, domain):
        r"""Sets the domain of this CreateDesktopReq.

        桌面分配的域。

        :param domain: The domain of this CreateDesktopReq.
        :type domain: str
        """
        self._domain = domain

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
        if not isinstance(other, CreateDesktopReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
